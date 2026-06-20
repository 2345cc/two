"""推箱子小游戏 - Streamlit 主入口"""

import time
import streamlit as st

from config.settings import DIFFICULTY_SETTINGS, DIRECTIONS
from core.game_engine import GameEngine
from ui.styles import apply_styles
from ui.game_ui import (
    render_board,
    render_info_panel,
    render_controls,
    render_win_overlay,
    render_difficulty_selector,
)
from utils.helpers import calculate_score, format_time


def init_state():
    if "game_started" not in st.session_state:
        st.session_state.game_started = False
    if "engine" not in st.session_state:
        st.session_state.engine = None
    if "difficulty" not in st.session_state:
        st.session_state.difficulty = None
    if "start_time" not in st.session_state:
        st.session_state.start_time = None
    if "game_over" not in st.session_state:
        st.session_state.game_over = False
    if "score" not in st.session_state:
        st.session_state.score = None
    if "stars" not in st.session_state:
        st.session_state.stars = None
    if "time_bonus" not in st.session_state:
        st.session_state.time_bonus = 0
    if "move_penalty" not in st.session_state:
        st.session_state.move_penalty = 0


def start_game(difficulty):
    st.session_state.difficulty = difficulty
    st.session_state.engine = GameEngine(difficulty)
    st.session_state.start_time = time.time()
    st.session_state.game_started = True
    st.session_state.game_over = False
    st.session_state.score = None
    st.session_state.stars = None


def handle_move(direction):
    if not st.session_state.engine or st.session_state.game_over:
        return

    dr, dc = DIRECTIONS[direction]
    moved = st.session_state.engine.move(dr, dc)

    if moved and st.session_state.engine.won:
        elapsed = time.time() - st.session_state.start_time
        cfg = DIFFICULTY_SETTINGS[st.session_state.difficulty]
        score, stars, t_bonus, m_penalty = calculate_score(
            cfg, elapsed, st.session_state.engine.moves
        )
        st.session_state.score = score
        st.session_state.stars = stars
        st.session_state.game_over = True
        st.session_state.time_bonus = t_bonus
        st.session_state.move_penalty = m_penalty


def main():
    st.set_page_config(page_title="推箱子", page_icon="📦", layout="wide")
    apply_styles()
    init_state()

    # 标题
    st.markdown(
        '<div class="game-title">📦 推箱子</div>'
        '<div class="game-subtitle">方向键 / WASD 移动 · 把箱子推到目标点即可过关</div>',
        unsafe_allow_html=True,
    )

    # === 首页 - 难度选择 ===
    if not st.session_state.game_started:
        selected = render_difficulty_selector()
        if selected:
            start_game(selected)
            st.rerun()
        return

    # === 游戏进行中 ===
    engine = st.session_state.engine
    cfg = DIFFICULTY_SETTINGS[st.session_state.difficulty]
    elapsed = time.time() - st.session_state.start_time
    time_limit = cfg["time_limit"]
    end_time = st.session_state.start_time + time_limit

    # 超时检查
    if not st.session_state.game_over and elapsed >= time_limit:
        st.session_state.game_over = True
        st.session_state.score = 0
        st.session_state.stars = 0

    # 左侧：游戏操作
    left_col, right_col = st.columns([2, 1])

    with left_col:
        render_info_panel(cfg, engine, elapsed)
        render_board(engine)

        # 方向控制按钮
        dir_action = render_controls()
        if dir_action:
            handle_move(dir_action)
            st.rerun()

        # 操作按钮
        c1, c2, c3 = st.columns([1, 1, 1])
        with c1:
            if st.button("↩️ 撤销", key="undo", use_container_width=True):
                engine.undo()
                st.rerun()
        with c2:
            if st.button("🔄 重置", key="reset", use_container_width=True):
                engine.reset_level()
                st.rerun()
        with c3:
            if st.button("🏠 首页", key="home", use_container_width=True):
                st.session_state.game_started = False
                st.rerun()

    # 右侧：信息面板
    with right_col:
        st.markdown(
            f'<div class="info-card">'
            f'<div class="label">难度</div>'
            f'<div style="font-size:1.3rem;font-weight:700;">'
            f'{cfg["emoji"]} {st.session_state.difficulty}</div>'
            f'<div style="color:#888;">{cfg["description"]}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<div class="info-card">'
            '<div class="label">键盘快捷键</div>'
            '<div style="font-size:2rem;text-align:center;padding:0.5rem 0;">'
            '<kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd>'
            '</div>'
            '<div style="color:#888;text-align:center;font-size:0.85rem;">'
            '↑ W &nbsp; ↓ S &nbsp; ← A &nbsp; → D</div>'
            '</div>',
            unsafe_allow_html=True,
        )

    # === 胜利 / 超时 ===
    if st.session_state.game_over:
        if st.session_state.score is not None and st.session_state.stars and st.session_state.stars > 0:
            render_win_overlay(
                st.session_state.score,
                st.session_state.stars,
                elapsed,
                engine.moves,
                st.session_state.time_bonus,
                st.session_state.move_penalty,
            )
        else:
            st.error(f"⏰ 时间到！未能在 {format_time(time_limit)} 内完成关卡。")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 重新挑战", use_container_width=True, type="primary"):
                engine.reset_level()
                st.session_state.start_time = time.time()
                st.session_state.game_over = False
                st.session_state.score = None
                st.rerun()
        with col2:
            if st.button("🏠 返回首页", use_container_width=True):
                st.session_state.game_started = False
                st.rerun()

    # === JavaScript: 键盘控制 + 实时计时器 ===
    if not st.session_state.game_over:
        st.markdown(f"""
        <div id="game-js-root" style="display:none;"
             data-end-time="{int(end_time * 1000)}"
             data-time-limit="{time_limit}"></div>
        <script>
        (function() {{
            // ========== 键盘控制 ==========
            var keyMap = {{
                'w': '⬆️', 'W': '⬆️', 'ArrowUp': '⬆️',
                's': '⬇️', 'S': '⬇️', 'ArrowDown': '⬇️',
                'a': '⬅️', 'A': '⬅️', 'ArrowLeft': '⬅️',
                'd': '➡️', 'D': '➡️', 'ArrowRight': '➡️',
            }};
            document.addEventListener('keydown', function(e) {{
                var text = keyMap[e.key];
                if (!text) return;
                e.preventDefault();
                var buttons = document.querySelectorAll('button');
                for (var i = 0; i < buttons.length; i++) {{
                    if (buttons[i].textContent.trim() === text) {{
                        buttons[i].click();
                        break;
                    }}
                }}
            }});

            // ========== 实时计时器 ==========
            var root = document.getElementById('game-js-root');
            var endTime = parseInt(root.getAttribute('data-end-time'));
            var timeLimit = parseInt(root.getAttribute('data-time-limit'));

            function pad(n) {{
                return n < 10 ? '0' + n : '' + n;
            }}

            function updateTimer() {{
                var now = Date.now();
                var remaining = Math.max(0, Math.ceil((endTime - now) / 1000));

                var m = Math.floor(remaining / 60);
                var s = remaining % 60;
                var text = pad(m) + ':' + pad(s);

                // 查找所有 timer 显示元素
                var elements = document.querySelectorAll('.timer-value');
                for (var i = 0; i < elements.length; i++) {{
                    elements[i].textContent = text;
                }}

                if (remaining <= 0) {{
                    window.location.reload();
                }}
            }}

            updateTimer();
            setInterval(updateTimer, 200);
        }})();
        </script>
        """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()