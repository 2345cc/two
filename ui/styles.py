"""推箱子 - CSS 样式"""

import streamlit as st


def apply_styles():
    st.markdown("""
    <style>
        .stApp {
            background: #f0f2f6;
        }
        .game-title {
            text-align: center;
            font-size: 2.2rem;
            font-weight: 700;
            color: #1a1a2e;
            padding: 0.5rem 0 0 0;
        }
        .game-subtitle {
            text-align: center;
            color: #888;
            font-size: 0.95rem;
            margin-bottom: 1rem;
        }

        /* 游戏面板 */
        .game-board {
            display: flex;
            justify-content: center;
            padding: 1rem 0;
        }
        .game-board table {
            border-collapse: collapse;
            background: #2d2d44;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 8px 32px rgba(0,0,0,0.18);
        }
        .game-board td {
            width: 52px;
            height: 52px;
            text-align: center;
            font-size: 26px;
            line-height: 52px;
        }

        /* 空地 */
        .cell-floor { background: #3a3a50; }
        /* 墙壁 */
        .cell-wall { background: #1a1a2e; }
        .cell-wall-inner {
            background: #2d2d44;
            border-radius: 4px;
            margin: 4px;
            height: calc(100% - 8px);
        }
        /* 目标点 */
        .cell-target { background: #3a3a50; }
        .cell-target-dot {
            width: 12px; height: 12px;
            background: #ff6b6b;
            border-radius: 50%;
            margin: 20px auto;
            animation: pulse 1.5s ease-in-out infinite;
        }
        /* 箱子 */
        .cell-box { background: #3a3a50; }
        .cell-box-inner {
            background: #e8a838;
            border-radius: 6px;
            margin: 6px;
            height: calc(100% - 12px);
            box-shadow: inset 0 -3px 0 #b07820;
        }
        /* 箱子在目标上 */
        .cell-box-done { background: #3a3a50; }
        .cell-box-done-inner {
            background: #4ecdc4;
            border-radius: 6px;
            margin: 6px;
            height: calc(100% - 12px);
            box-shadow: inset 0 -3px 0 #2ea89f;
            animation: glow 1.5s ease-in-out infinite alternate;
        }
        /* 玩家 */
        .cell-player { background: #3a3a50; }
        .cell-player-inner {
            font-size: 30px;
            line-height: 52px;
        }
        /* 玩家在目标上 */
        .cell-player-target { background: #3a3a50; }

        @keyframes pulse {
            0%, 100% { opacity: 0.6; transform: scale(0.8); }
            50% { opacity: 1; transform: scale(1.1); }
        }
        @keyframes glow {
            from { box-shadow: 0 0 4px #4ecdc4; }
            to { box-shadow: 0 0 12px #4ecdc4; }
        }

        /* 信息面板 */
        .info-card {
            background: white;
            border-radius: 12px;
            padding: 1.2rem;
            box-shadow: 0 2px 8px rgba(0,0,0,0.06);
            margin-bottom: 0.8rem;
        }
        .info-card .label {
            color: #888;
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .info-card .value {
            font-size: 1.6rem;
            font-weight: 700;
            color: #1a1a2e;
        }
        .info-card .value.small {
            font-size: 1.1rem;
        }

        /* 胜利弹窗 */
        .win-overlay {
            text-align: center;
            padding: 2rem;
            background: linear-gradient(135deg, #667eea, #764ba2);
            border-radius: 20px;
            color: white;
            margin: 1rem 0;
            box-shadow: 0 8px 32px rgba(102,126,234,0.4);
        }
        .win-overlay h2 {
            font-size: 2rem;
            margin-bottom: 0.5rem;
        }
        .win-overlay .stars {
            font-size: 2.5rem;
            margin: 0.5rem 0;
        }
        .win-overlay .score {
            font-size: 3rem;
            font-weight: 800;
            margin: 0.5rem 0;
        }

        /* 控制按钮 */
        .ctrl-btn {
            width: 60px;
            height: 60px;
            font-size: 24px !important;
            border-radius: 12px !important;
            border: none !important;
        }
        .ctrl-btn:hover {
            filter: brightness(1.1);
        }
        div[data-testid="stHorizontalBlock"] > div {
            gap: 4px;
        }
        .stButton button {
            border-radius: 10px;
            font-weight: 600;
        }
    </style>
    """, unsafe_allow_html=True)