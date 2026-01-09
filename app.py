import streamlit as st
import pandas as pd   # ⭐ [추가] CSV를 읽고 표(DataFrame)를 다루기 위해 pandas 필요

# ============================
# 1) 페이지 기본 설정
# ============================
st.set_page_config(
    page_title="도시 인구 대시보드",
    layout="wide",
    page_icon="🏙️"   # ⭐ [추가] 브라우저 탭에 아이콘 표시 (기능엔 영향 없음, UI 개선)
)

# ============================
# 2) 제목 / 설명
# ============================
st.title("🏙️ 대한민국 도시 인구 대시보드")

# ⭐ [수정]
# 기존: "Streamlit으로 만드는 나만의 첫 웹 대시보드입니다."
# 변경 이유: 지금 단계가 'CSV 읽기'라는 걸 사용자에게 명확히 알리기 위해
st.write("Step 2: CSV 데이터를 읽어서 표로 보여줍니다.")

# ============================
# 3) CSV 데이터 로드
# ============================

# ⭐ [추가]
# pandas를 이용해 data/population.csv 파일을 읽어 DataFrame으로 변환
# → 이 한 줄이 '파일 → 파이썬 메모리'로 데이터가 들어오는 핵심 지점
df = pd.read_csv("data/population.csv")

# ============================
# 4) 사이드바 입력 UI (⭐ Step 3의 핵심 추가)
# ============================

# ⭐ [추가]
# 왼쪽 사이드바 영역에 '필터' 섹션 생성
# → 메인 화면과 '입력 영역'을 시각적으로 분리
st.sidebar.header("🔎 필터")

# ⭐ [추가]
# 데이터에 들어 있는 연도/도시 목록을 미리 준비
# unique(): 중복 제거
# sorted(): 보기 좋게 정렬
years = sorted(df["연도"].unique())
cities = sorted(df["도시"].unique())

# ⭐ [추가]
# 연도는 하나만 선택 → selectbox 사용
selected_year = st.sidebar.selectbox(
    "연도 선택",
    years
)

# ⭐ [추가]
# 도시는 여러 개 선택 가능 → multiselect 사용
# default=cities:
# → 처음 열었을 때 '전체 도시 선택 상태'로 시작
selected_cities = st.sidebar.multiselect(
    "도시 선택",
    cities,
    default=cities
) # multiselect("텍스트",요소,초기값(default))

# ============================
# 5) 필터링 처리 로직 (⭐ Step 3의 핵심)
# ============================

# ⭐ [추가]
# 사이드바에서 선택한 값으로 DataFrame을 줄임
# 조건 1: 선택한 연도만 남긴다
# 조건 2: 선택한 도시만 남긴다
# & 로 두 조건을 동시에 만족하는 행만 추출
filtered = df[ # >> df[필터링 조건] -> 최종적으로 "필터링 조건"에 맞는 데이터 리스트들만 저장.
    (df["연도"] == selected_year) &
    (df["도시"].isin(selected_cities))
]
st.text(df["도시"].isin(selected_cities)) # >> Index 0번부터 끝번까지 해당 조건에 부합하는 "도시"들은 True
st.text((df["연도"] == selected_year)) # >> Index 0번부터 끝번까지 해당 조건에 부합하는 "연도"들은 True
st.text(df["도시"].isin(selected_cities) & (df["연도"] == selected_year)) # >> 동시에 True를 만족하는 Index들만 True값 최종 반환.
st.text(filtered)

# ============================
# 6) 화면 출력 (필터 결과 표시)
# ============================

st.subheader("🎯 필터 결과")

# ⭐ [추가]
# 현재 사용자가 어떤 조건을 선택했는지 한 줄로 보여줌
# → 대시보드에서 '현재 상태 표시'는 매우 중요
st.caption(
    f"현재 선택: 연도={selected_year}, 도시={len(selected_cities)}개"
)

# ⭐ [수정]
# 기존에는 df(전체 데이터)를 보여줬다면
# → 이제는 filtered(필터링된 결과)를 보여줌
st.dataframe(filtered, use_container_width=True)