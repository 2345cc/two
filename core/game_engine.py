"""推箱子核心游戏引擎"""

import copy
from config.settings import LEVELS


class GameEngine:
    """游戏引擎 - 处理所有游戏逻辑"""

    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.levels = LEVELS[difficulty]
        self.current_level = 0
        self.map = None
        self.original_map = None
        self.player_pos = None
        self.targets = []
        self.boxes = []
        self.moves = 0
        self.history = []
        self.won = False
        self.load_level(0)

    def load_level(self, level_index):
        """加载关卡"""
        self.current_level = level_index
        level_data = self.levels[level_index]
        self.original_map = copy.deepcopy(level_data["map"])
        self.map = copy.deepcopy(level_data["map"])
        self.moves = 0
        self.history = []
        self.won = False
        self._scan_map()

    def _scan_map(self):
        """扫描地图，记录玩家/箱子/目标位置"""
        self.player_pos = None
        self.targets = []
        self.boxes = []
        for r in range(len(self.map)):
            for c in range(len(self.map[0])):
                cell = self.map[r][c]
                if cell == 4:
                    self.player_pos = (r, c)
                elif cell == 2:
                    self.boxes.append((r, c))
                elif cell == 3:
                    self.targets.append((r, c))
                elif cell == 5:
                    self.boxes.append((r, c))
                    self.targets.append((r, c))
                elif cell == 6:
                    self.player_pos = (r, c)
                    self.targets.append((r, c))

    def move(self, dr, dc):
        """移动玩家

        Args:
            dr: 行方向偏移 (-1上 / 1下 / 0)
            dc: 列方向偏移 (-1左 / 1右 / 0)

        Returns:
            bool: 是否成功移动
        """
        if not self.player_pos or self.won:
            return False

        r, c = self.player_pos
        nr, nc = r + dr, c + dc

        # 边界检查
        if not (0 <= nr < len(self.map) and 0 <= nc < len(self.map[0])):
            return False

        target_cell = self.map[nr][nc]

        # 墙壁
        if target_cell == 1:
            return False

        # === 推箱子 ===
        if target_cell in (2, 5):
            nnr, nnc = nr + dr, nc + dc
            if not (0 <= nnr < len(self.map) and 0 <= nnc < len(self.map[0])):
                return False
            next_cell = self.map[nnr][nnc]
            if next_cell in (1, 2, 5):
                return False  # 推不动

            self.history.append(copy.deepcopy(self.map))

            box_was_on_target = (target_cell == 5)
            box_will_be_on_target = ((nnr, nnc) in self.targets)

            # 玩家原来位置
            player_was_on_target = ((r, c) in self.targets)
            self.map[r][c] = 3 if player_was_on_target else 0

            # 箱子新位置
            self.map[nnr][nnc] = 5 if box_will_be_on_target else 2

            # 玩家新位置
            self.map[nr][nc] = 6 if box_was_on_target else 4

            self.player_pos = (nr, nc)
            self.moves += 1
            self._update_box_list()
            self._check_win()
            return True

        # === 空地 / 目标 ===
        if target_cell in (0, 3):
            self.history.append(copy.deepcopy(self.map))

            player_was_on_target = ((r, c) in self.targets)
            self.map[r][c] = 3 if player_was_on_target else 0

            is_target = ((nr, nc) in self.targets)
            self.map[nr][nc] = 6 if is_target else 4

            self.player_pos = (nr, nc)
            self.moves += 1
            return True

        return False

    def _update_box_list(self):
        """更新箱子列表"""
        self.boxes = []
        for r in range(len(self.map)):
            for c in range(len(self.map[0])):
                if self.map[r][c] in (2, 5):
                    self.boxes.append((r, c))

    def _check_win(self):
        """检查是否胜利（所有目标点都有箱子）"""
        for t in self.targets:
            r, c = t
            if self.map[r][c] != 5:
                return False
        self.won = True
        return True

    def undo(self):
        """撤销一步"""
        if not self.history:
            return False
        self.map = self.history.pop()
        self.moves -= 1
        self.won = False
        self._scan_map()
        return True

    def reset_level(self):
        """重置当前关卡"""
        self.map = copy.deepcopy(self.original_map)
        self.moves = 0
        self.history = []
        self.won = False
        self._scan_map()

    def get_level_name(self):
        return self.levels[self.current_level]["name"]

    def has_next_level(self):
        return self.current_level < len(self.levels) - 1

    def next_level(self):
        if self.has_next_level():
            self.load_level(self.current_level + 1)
            return True
        return False