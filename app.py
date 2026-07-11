import streamlit as st
import pandas as pd
import requests
import time

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="cs_club — 축제 부스 안내",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 기존 HTML/CSS 감성을 유지하기 위한 가벼운 스타일링
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=JetBrains+Mono:wght@400;500&disabled=true');
    .main-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 3rem;
        font-weight: 700;
        line-height: 1.2;
        margin-bottom: 1rem;
    }
    .accent { color: #3A5CFF; }
    .terminal-box {
        background-color: #0D1117;
        color: #C9D1D9;
        font-family: 'JetBrains Mono', monospace;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #3FE07A;
    }
    .badge {
        background-color: #EEF1FF;
        color: #3A5CFF;
        padding: 4px 12px;
        border-radius: 100px;
        font-size: 0.85rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# --- 사이드바: [기능 4] 인스타그램 및 깃허브 연동 ---
with st.sidebar:
    st.markdown("### 🌐 cs_club 공식 채널")
    st.text("동아리의 최신 소식을 확인하세요!")
    # 인스타그램, 깃허브 연동 버튼
    st.link_button("📸 Instagram 바로가기", "https://www.instagram.com", use_container_width=True)
    st.link_button("💻 GitHub 저장소 방문", "https://github.com", use_container_width=True)
    st.markdown("---")
    st.caption("cs_club © 2026 · 공학관 3층 302호")

# --- 메인 화면 시작 ---
# 헤더 영역
col_logo, col_badge = st.columns([1, 8])
with col_logo:
    st.subheader("🟢 cs_club")
with col_badge:
    st.markdown('<span class="badge">2026 축제</span>', unsafe_allow_html=True)

st.markdown("---")

# HERO 섹션
col_hero, col_term = st.columns([1.1, 0.9], gap="large")

with col_hero:
    st.markdown('<div class="main-title">우리는 만들고,<br>부수고,<br>다시 <span class="accent">만듭니다.</span></div>', unsafe_allow_html=True)
    st.write("컴퓨터과학 동아리가 1년 동안 준비한 8개 프로젝트를 축제 부스에서 직접 체험해보세요. 게임, AI, 로봇, 보안까지 — 만든 사람이 직접 설명해 드립니다.")
    
    st.markdown("#### 📊 부스 실시간 정보")
    stat1, stat2, stat3 = st.columns(3)
    stat1.metric(label="참가 팀", value="8 개 팀")
    stat2.metric(label="부스 위치", value="공학관 302호")
    stat3.metric(label="운영 시간", value="10:00 ~ 16:00")

with col_term:
    st.markdown("""
    <div class="terminal-box">
        <p style="color:#6E7681; margin-bottom:5px;">💻 cs_club — zsh</p>
        <p><span style="color:#3FE07A;">$</span> whoami<br><span style="color:#FFF;">컴퓨터과학 동아리</span></p>
        <p><span style="color:#3FE07A;">$</span> cat about.txt<br><span style="color:#FFF;">코드로 아이디어를 현실로 만드는 사람들.</span></p>
        <p><span style="color:#3FE07A;">$</span> ls teams/ | wc -l<br><span style="color:#FFF;">8</span></p>
        <p><span style="color:#3FE07A;">$</span> echo "오늘 부스에 놀러오세요"<br><span style="color:#6E7681;">오늘 부스에 놀러오세요 ▒</span></p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# --- [기능 1] API 연동 (실시간 서버 상태 및 축제 환율/날씨 정보 예시) ---
st.markdown("### 🔌 [LIVE] 실시간 외부 데이터 연동 (API)")
st.write("외부 오픈 API와 동아리 자체 테스트 API 데이터를 실시간으로 동기화합니다.")

if st.button("🔄 실시간 데이터 동기화 갱신 (API Call)"):
    with st.spinner("API 서버에서 데이터를 받아오는 중..."):
        time.sleep(0.8) # API 호출 시뮬레이션
        try:
            # 예시: 공공 날씨 API 또는 간단한 무료 API 연동 (여기서는 기상청/무료 오픈 API 구조 예시)
            # 실제 사용 시 호출할 API URL을 입력하시면 됩니다.
            response = requests.get("https://api.open-meteo.com/v1/forecast?latitude=37.5665&longitude=126.9780&current_weather=true")
            if response.status_code == 200:
                weather_data = response.json()["current_weather"]
                st.success("✅ API 연동 성공! 실시간 데이터가 업데이트되었습니다.")
                api_col1, api_col2, api_col3 = st.columns(3)
                api_col1.info(f"🌐 중앙 API 서버 상태: **정상 (RUNNING)**")
                api_col2.info(f"🌤️ 현재 행사장 주변 기온: **{weather_data['temperature']}°C**")
                api_col3.info(f"💨 현재 풍속: **{weather_data['windspeed']} km/h**")
            else:
                st.warning("API 연결은 성공했으나 데이터를 가져오지 못했습니다. (Mock 데이터로 대체)")
        except:
            st.error("API 서버에 연결할 수 없습니다. 네트워크 상태를 확인하세요.")
else:
    st.info("💡 위의 버튼을 누르면 실시간으로 API 데이터를 호출하여 대시보드를 동기화합니다.")

st.markdown("---")

# 동아리 소개 섹션
st.markdown("### 💡 우리 동아리를 소개합니다")
ab1, ab2, ab3 = st.columns(3)
with ab1:
    st.subheader("01 배워서 만든다")
    st.write("수업이 아니라 팀 프로젝트로 배웁니다. 아이디어 → 설계 → 구현까지 직접 진행합니다.")
with ab2:
    st.subheader("02 분야는 자유롭게")
    st.write("웹, 앱, 게임, AI, 로봇, 보안 등 팀마다 원하는 분야를 정해 프로젝트를 진행합니다.")
with ab3:
    st.subheader("03 축제에서 공개")
    st.write("1년의 결과물을 축제 부스에서 방문객이 직접 체험할 수 있도록 전시합니다.")

st.markdown("---")

# 8개 팀 소개 섹션 (그리드 레이아웃)
st.markdown("### 🚀 부스에서 만나볼 8개 팀")
st.write("각 팀 부스에서 실제 시연을 볼 수 있어요. 궁금한 점은 팀원에게 자유롭게 물어보세요.")

teams = [
    {"id": "TEAM_01", "name": "AI 비전팀", "desc": "얼굴 인식으로 즉석 사진을 꾸며주는 AI 포토부스를 시연합니다.", "tags": ["Python", "OpenCV", "TensorFlow"]},
    {"id": "TEAM_02", "name": "게임 개발팀", "desc": "직접 만든 미니게임 3종을 아케이드 형태로 체험할 수 있습니다.", "tags": ["Unity", "C#"]},
    {"id": "TEAM_03", "name": "웹 개발팀", "desc": "이 홈페이지와 축제 부스 지도 웹앱을 직접 기획하고 만들었습니다.", "tags": ["React", "Node.js"]},
    {"id": "TEAM_04", "name": "알고리즘 연구회", "desc": "방문객과 실시간으로 겨루는 코딩 배틀 이벤트를 진행합니다.", "tags": ["C++", "문제풀이"]},
    {"id": "TEAM_05", "name": "로봇공학팀", "desc": "직접 만든 라인트레이서 로봇으로 미니 레이싱 대회를 엽니다.", "tags": ["Arduino", "C"]},
    {"id": "TEAM_06", "name": "정보보안팀", "desc": "가벼운 난이도의 해킹 챌린지(CTF)를 체험해볼 수 있습니다.", "tags": ["Linux", "Security"]},
    {"id": "TEAM_07", "name": "앱 개발팀", "desc": "축제 부스를 돌며 도장을 모으는 스탬프 투어 앱을 선보입니다.", "tags": ["Flutter", "Firebase"]},
    {"id": "TEAM_08", "name": "데이터사이언스팀", "desc": "동아리 1년 활동 데이터를 시각화한 대시보드를 전시합니다.", "tags": ["Python", "Pandas", "D3.js"]}
]

# 4열로 나누어 팀 카드 배치
for i in range(0, len(teams), 4):
    cols = st.columns(4)
    for j in range(4):
        if i + j < len(teams):
            team = teams[i + j]
            with cols[j]:
                with st.container(border=True):
                    st.caption(f"{team['id']} | {i+j+1:02d} / 08")
                    st.subheader(team['name'])
                    st.write(team['desc'])
                    # 태그 정렬
                    st.markdown(" ".join([f"`{t}`" for t in team['tags']]))

st.markdown("---")

# --- [기능 2] AI실 위치 지도 ---
st.markdown("### 📍 [지도] AI실 부스 위치 안내 (공학관 302호)")
st.write("축제가 열리는 공학관의 정확한 위경도 좌표 인근 지도입니다. 내비게이션으로 활용하세요!")

# 서울 중심 혹은 특정 대학교 공학관 가상 좌표 설정 (예시: 서울 시청 인근 좌표 기준 가상 마킹)
# 실제 학교 위치의 위도(lat), 경도(lon)로 수정하시면 정확하게 표시됩니다.
map_data = pd.DataFrame({
    'lat': [37.5665],
    'lon': [126.9780]
})
st.map(map_data, zoom=16)

st.markdown("---")

# --- [기능 3] 활동사진 첨부 기능 ---
st.markdown("### 📸 [참여] 동아리 활동사진 전시 및 첨부관")
st.write("동아리 부원이나 방문객이 축제 현장 사진을 직접 업로드하여 공유할 수 있는 공간입니다.")

# 사진 업로드 컴포넌트
uploaded_file = st.file_uploader("축제 인증샷이나 동아리 활동 사진을 업로드해주세요 (PNG, JPG)", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    st.success("🎉 사진이 성공적으로 업로드되었습니다!")
    # 업로드한 사진 화면에 출력
    st.image(uploaded_file, caption="방금 업로드된 따끈따끈한 현장 사진!", use_container_width=True)

# 기본 예시 사진 공간 (Mock 갤러리)
st.markdown("#### 🖼️ 실시간 활동 사진 갤러리")
gal_col1, gal_col2 = st.columns(2)
with gal_col1:
    st.image("https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=500", caption="지난 학기 해커톤 개발 현장", use_container_width=True)
with gal_col2:
    st.image("https://images.unsplash.com/photo-1531482615713-2afd69097998?w=500", caption="로봇공학팀 하드웨어 빌드 테스트", use_container_width=True)
