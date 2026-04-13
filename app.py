import streamlit as st

# 페이지 제목 및 설명
st.title("모임 회비 계산기")
st.write("총 금액과 인원 수를 입력하면 1인당 금액과 팁 포함 총 금액을 계산합니다.")

# 입력 영역 (왼쪽)
col1, col2 = st.columns([2, 1])

with col1:
    # 사용자 입력
    total_amount = st.text_input("총 금액 (원)")
    num_people = st.text_input("인원 수 (명)")
    tip_percent = st.slider("팁/서비스 비율 (%)", 0, 20, 0)

    # 버튼
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        clear = st.button("Clear")
    with col_btn2:
        submit = st.button("Submit")

# 초기화 기능
if clear:
    st.experimental_rerun()

# 결과 영역 (오른쪽)
with col2:
    st.subheader("결과")

    per_person = ""
    total_with_tip = ""

    if submit:
        # 입력값 검증
        if not total_amount or not num_people:
            st.error("반드시 입력해야 합니다.")
        else:
            try:
                total_amount = float(total_amount)
                num_people = int(num_people)

                # 계산
                tip_amount = total_amount * (tip_percent / 100)
                total_with_tip = total_amount + tip_amount
                per_person = total_with_tip / num_people

                # 결과 출력
                st.text_input("1인당 금액 (원)", f"{per_person:,.0f}", disabled=True)
                st.text_input("팁 포함 총 금액 (원)", f"{total_with_tip:,.0f}", disabled=True)

            except:
                st.error("숫자를 올바르게 입력하세요.")


# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
