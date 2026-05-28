import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# 5개 법인 마스터 데이터
COMPANY_PROFILES = {
    "주식회사 아이카": {"reg_no": "503-88-01369", "ceo": "김영혁", "address": "경기도 수원시 권선구 수인로 43-2 (서둔동)"},
    "주식회사 달카": {"reg_no": "188-81-02156", "ceo": "최근자", "address": "경기도 수원시 권선구 수인로 43-2, 2층 (서둔동)"},
    "주식회사 렌트로": {"reg_no": "880-86-02029", "ceo": "김효진", "address": "경기도 수원시 권선구 효탑로16번길 26 (탑동)"},
    "주식회사 동행카": {"reg_no": "359-81-02777", "ceo": "서동오", "address": "경기도 수원시 권선구 수인로 43-2, 1층 (서둔동)"},
    "서현렌트카 주식회사": {"reg_no": "886-88-00095", "ceo": "황대남", "address": "경기도 화성시 융건로 47-6 (기안동)"}
}

def generate_report():
    selected_company = company_combobox.get()
    car_name = car_name_entry.get()

    if not car_name:
        messagebox.showwarning("입력 누락", "차량명을 입력해 주세요!")
        return

    comp_info = COMPANY_PROFILES[selected_company]

    # 텍스트 결과 생성
    report = f"==================================================\n"
    report += f" 🚗 [차량 등록 프로세스 관리] - {car_name} ({selected_company})\n"
    report += f"==================================================\n\n"

    report += f"--------- [1단계: 시청 제출 서류 (차량등록 허가)] ---------\n"
    report += f" ✍️ [직접 작성 필수]\n"
    report += f"   ⬜ 변경등록신청서 (출력 및 작성 필요)\n"
    report += f"   ⬜ 이사회의결서 (법인도장 날인 필요)\n"
    report += f"   ⬜ 신구대조표 (작성 필요)\n"
    report += f" 📂 [수집/첨부 서류]\n"
    report += f"   ⬜ 견적서\n"
    report += f"   ⬜ 매매상태확인서 (매매계약서)\n"
    report += f"   ⬜ 법인 기본서류 3종 세트:\n"
    report += f"      - 사업자등록증 ({comp_info['reg_no']})\n"
    report += f"      - 법인 등기부등본\n"
    report += f"      - 법인 인감증명서\n"
    report += f" 💡 승인 완료 시 ➔ '시청 공문' 수령 확인 필수!\n\n"

    report += f"--------- [2단계: 자동차등록사업소 (번호판 및 등록증 수령)] ---------\n"
    report += f" ✍️ [직접 작성 필수]\n"
    report += f"   ⬜ 자동차 등록 신청서\n"
    report += f"   ⬜ 위임장 (대리인 등록 시 필수)\n"
    report += f" 📂 [수집/첨부 서류]\n"
    report += f"   ⬜ 시청 공문 (1단계 결과물)\n"
    report += f"   ⬜ 사업자등록증 및 계약사실 증명원\n"
    report += f"   ⬜ 전자수입인지\n"
    report += f"   ⬜ 자동차제작증\n"
    report += f"   ⬜ 저공해 인증 (해당 차량인 경우)\n"
    report += f"   ⬜ 법인 기본서류 3종 세트 (인감, 등본, 사본)\n\n"

    report += f"📌 [법인 행정 정보 안내]\n"
    report += f" - 제출처 기준 주소: {comp_info['address']}\n"
    report += f" - 법인 인감 날인 시 대표자 [{comp_info['ceo']}] 이름 확인 바랍니다."

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, report)

# GUI 세팅
root = tk.Tk()
root.title("경영지원팀 자동차 등록 서류 시스템 v1.1")
root.geometry("600x700")

# 입력 구역 (프레임)
input_frame = tk.Frame(root, pady=10)
input_frame.pack(fill="x")

tk.Label(input_frame, text="법인 선택:", font=("맑은 고딕", 10, "bold")).grid(row=0, column=0, padx=10, pady=5, sticky="e")
company_combobox = ttk.Combobox(input_frame, values=list(COMPANY_PROFILES.keys()), state="readonly", width=30)
company_combobox.grid(row=0, column=1, padx=10, pady=5, sticky="w")
company_combobox.set("주식회사 아이카")

tk.Label(input_frame, text="차량명 입력:", font=("맑은 고딕", 10, "bold")).grid(row=1, column=0, padx=10, pady=5, sticky="e")
car_name_entry = tk.Entry(input_frame, width=33)
car_name_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")

# 버튼
btn = tk.Button(root, text="단계별 필수 서류 및 양식 체크리스트 생성", command=generate_report, bg="#4CAF50", fg="white", font=("맑은 고딕", 11, "bold"))
btn.pack(fill="x", padx=20, pady=10)

# 출력 구역
output_text = tk.Text(root, font=("Consolas", 11), padx=10, pady=10)
output_text.pack(fill="both", expand=True, padx=20, pady=10)

root.mainloop()
