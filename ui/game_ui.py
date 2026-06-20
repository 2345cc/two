"""推箱子 - Streamlit 游戏界面渲染"""

import streamlit as st
from utils.helpers import format_time, star_display


def render_board(engine):
    """渲染游戏地图"""
    rows = len(engine.map)
    cols = len(engine.map[0])

    html = '<div class="game-board"><table>'
    for r in range(rows):
        html += "<tr>"
        for c in range(cols):
            cell = engine.map[r][c]
            is_target = (r, c) in engine.targets

            if cell == 1:
                html += '<td class="cell-wall"><div class="cell-wall-inner"></div></td>'
            elif cell == 2:
                html += '<td class="cell-box"><div class="cell-box-inner">📦</div></td>'
            elif cell == 3:
                html += '<td class="cell-target"><div class="cell-target-dot"></div></td>'
            elif cell == 4:
                html += '<td class="cell-player"><div class="cell-player-inner">🧑</div></td>'
            elif cell == 5:
                html += '<td class="cell-box-done"><div class="cell-box-done-inner">✅</div></td>'
            elif cell == 6:
                html += '<td class="cell-player-target"><div class="cell-player-inner">🧑</div></td>'
            else:
                html += f'<td class="cell-floor">{"·" if is_target else ""}</td>'
        html += "</tr>"
    html += "</table></div>"

    st.markdown(html, unsafe_allow_html=True)


def render_info_panel(difficulty_config, engine, time_used):
    """渲染信息面板"""
    time_limit = difficulty_config["time_limit"]
    remaining = max(0, time_limit - time_used)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(
            f'<div class="info-card"><div class="label">关卡</div>'
            f'<div class="value small">{engine.get_level_name()}</div></div>',
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f'<div class="info-card"><div class="label">步数</div>'
            f'<div class="value">{engine.moves}</div></div>',
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f'<div class="info-card"><div class="label">剩余时间</div>'
            f'<div class="value {"small" if remaining >= 100 else ""}">'
            f'<span class="timer-value">{format_time(remaining)}</span></div></div>',
            unsafe_allow_html=True,
        )
    with col4:
        box_done = sum(1 for b in engine.boxes if b in engine.targets)
        total = len(engine.targets) or 1
        st.markdown(
            f'<div class="info-card"><div class="label">进度</div>'
            f'<div class="value small">{box_done}/{total}</div></div>',
            unsafe_allow_html=True,
        )


def render_controls():
    """渲染方向控制按钮"""
    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        pass
    with c2:
        if st.button("⬆️", key="up", use_container_width=False):
            return "up"
    with c3:
        pass

    c4, c5, c6 = st.columns([1, 1, 1])
    with c4:
        if st.button("⬅️", key="left", use_container_width=False):
            return "left"
    with c5:
        if st.button("⬇️", key="down", use_container_width=False):
            return "down"
    with c6:
        if st.button("➡️", key="right", use_container_width=False):
            return "right"

    return None


def render_win_overlay(score, stars, time_used, moves, time_bonus, move_penalty):
    """渲染胜利界面"""
    st.balloons()
    st.markdown(
        f'<div class="win-overlay">'
        f'<h2>🎉 恭喜通关！</h2>'
        f'<div class="stars">{star_display(stars)}</div>'
        f'<div class="score">{score} 分</div>'
        f'<p>用时 {format_time(time_used)} | 步数 {moves}</p>'
        f'<p>时间奖励 +{time_bonus} 分 | 步数惩罚 -{move_penalty} 分</p>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_difficulty_selector():
    """渲染难度选择界面"""
    st.markdown("## 🎮 选择难度")
    st.markdown("选择难度后即可开始游戏，将箱子推到红色目标点即可过关！")

    from config.settings import DIFFICULTY_SETTINGS

    cols = st.columns(3)
    difficulties = list(DIFFICULTY_SETTINGS.keys())

    for i, (col, diff) in enumerate(zip(cols, difficulties)):
        cfg = DIFFICULTY_SETTINGS[diff]
        with col:
            st.markdown(
                f'<div class="info-card" style="text-align:center;cursor:pointer;">'
                f'<div style="font-size:3rem;">{cfg["emoji"]}</div>'
                f'<div style="font-size:1.3rem;font-weight:700;">{diff}</div>'
                f'<div style="color:#888;font-size:0.85rem;">{cfg["description"]}</div>'
                f'<div style="color:#888;font-size:0.85rem;">基础分 {cfg["base_score"]} | '
                f'{"⭐" * (3 - i)}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
            if st.button(f"🎮 开始 {diff}", key=f"start_{diff}", use_container_width=True):
                return diff
    return None