# 파일명: app.py

import streamlit as st

st.set_page_config(page_title="MBTI 추천 앱", page_icon="🧠", layout="centered")

st.title("🧠 MBTI 기반 직업 & 취미 추천")

st.write("당신의 MBTI 유형을 선택하면, 어울리는 직업과 취미를 추천해드려요!")

mbti_types = [
    "ISTJ", "ISFJ", "INFJ", "INTJ",
    "ISTP", "ISFP", "INFP", "INTP",
    "ESTP", "ESFP", "ENFP", "ENTP",
    "ESTJ", "ESFJ", "ENFJ", "ENTJ"
]

selected_mbti = st.selectbox("👉 당신의 MBTI는 무엇인가요?", mbti_types)

# 데이터베이스 (간단한 예시)
mbti_data = {
    "ISTJ": {
        "직업": ["회계사", "군인", "판사"],
        "취미": ["퍼즐 맞추기", "도서 읽기", "정원 가꾸기"]
    },
    "ENFP": {
        "직업": ["마케터", "작가", "콘텐츠 크리에이터"],
        "취미": ["여행", "그림 그리기", "즉흥 연기"]
    },
    "INFJ": {
        "직업": ["상담가", "작가", "교사"],
        "취미": ["일기 쓰기", "명상", "심리학 책 읽기"]
    },
    "ESTP": {
        "직업": ["기업가", "경찰관", "스포츠 선수"],
        "취미": ["스카이다이빙", "자동차 튜닝", "보드 타기"]
    },
    # 필요에 따라 더 추가 가능
}

# 기본값 처리
info = mbti_data.get(selected_mbti, {
    "직업": ["정보 없음"],
    "취미": ["정보 없음"]
})

# 결과 출력
st.subheader(f"✨ {selected_mbti} 유형 추천")
st.markdown("#### 어울리는 직업:")
for job in info["직업"]:
    st.markdown(f"- {job}")

st.markdown("#### 추천 취미:")
for hobby in info["취미"]:
    st.markdown(f"- {hobby}")

st.markdown("---")
st.caption("🚀 이 앱은 streamlit만 사용하여 제작되었습니다.")
