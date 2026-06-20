"""辅助函数 - 计时与计分"""

from config.settings import STAR_THRESHOLDS


def calculate_score(difficulty_config, time_used, moves):
    """计算得分与星级

    Returns:
        (total_score, stars, time_bonus, move_penalty)
    """
    time_limit = difficulty_config["time_limit"]
    base_score = difficulty_config["base_score"]
    multiplier = difficulty_config["difficulty_multiplier"]

    # 步数惩罚（超过10步后每步扣2分）
    move_penalty = max(0, moves - 10) * 2

    # 时间奖励
    time_ratio = time_used / max(time_limit, 1)
    time_bonus = int(max(0, (1 - time_ratio) * base_score * multiplier))

    # 星级判定
    if time_ratio <= STAR_THRESHOLDS[3]:
        stars = 3
    elif time_ratio <= STAR_THRESHOLDS[2]:
        stars = 2
    else:
        stars = 1

    total = max(0, base_score - move_penalty + time_bonus)
    return total, stars, time_bonus, move_penalty


def format_time(seconds):
    """格式化时间为 MM:SS"""
    m = int(seconds // 60)
    s = int(seconds % 60)
    return f"{m:02d}:{s:02d}"


def star_display(stars):
    """返回星级 emoji 字符串"""
    return "⭐" * stars + "☆" * (3 - stars)