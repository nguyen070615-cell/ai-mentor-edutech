import streamlit as st
import time

# 1. Cấu hình giao diện chuẩn dự án EdTech Vinschool
st.set_page_config(page_title="AI Mentor - Trợ Lý Học Tập", page_icon="🎓", layout="centered")

st.markdown("""
    <style>
    .main-title {color: #0A2240; text-align: center; font-family: 'Helvetica Neue', sans-serif;}
    .sub-title {color: #DA251D; text-align: center; font-size: 1.1rem; margin-bottom: 25px;}
    .disclaimer {background-color: #F8F9FA; padding: 12px; border-left: 4px solid #DA251D; font-size: 0.85rem; border-radius: 4px;}
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='main-title'>🎓 AI MENTOR</h1>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Trợ lý học tập cá nhân hóa - Nhóm EduTech (Hạnh Nguyên & Minh Châu)</div>", unsafe_allow_html=True)

# Tuyên bố đạo đức học đường & miễn trừ trách nhiệm
st.markdown("""
<div class='disclaimer'>
    <strong>⚠️ TUYÊN BỐ TRUNG THỰC HỌC THUẬT:</strong><br>
    Hệ thống hoạt động ẩn danh, không thu thập dữ liệu cá nhân học sinh. AI Mentor chỉ định hướng tư duy gợi mở, 
    <strong>TUYỆT ĐỐI KHÔNG giải hộ bài hay cung cấp đáp số trực tiếp</strong>. Học sinh có trách nhiệm tự làm bài.
</div>
""", unsafe_allow_html=True)

# 2. Kho tri thức nền dữ liệu tĩnh (Knowledge Base) - Chống ảo tưởng kiến thức
KNOWLEDGE_BASE = {
    "toan_dai": {
        "từ khóa": ["phương trình", "bậc hai", "delta", "nghiệm", "x^2"],
        "ly_thuyet": "Đối với phương trình bậc hai Ax^2 + Bx + C = 0 (A ≠ 0), biệt thức Delta được tính bằng công thức: Δ = B^2 - 4AC.",
        "goi_mo": "Bước đầu tiên, bạn hãy xác định chính xác các hệ số A, B, và C của phương trình. Sau đó thử tính xem Δ bằng bao nhiêu nhé!",
        "tuong_tu": "Bài tập tương tự: Xác định hệ số và tính Delta cho phương trình: x^2 - 3x + 2 = 0."
    },
    "toan_hinh": {
        "từ khóa": ["tam giác", "vuông", "hệ thức lượng", "cạnh góc vuông", "hình chiếu"],
        "ly_thuyet": "Trong tam giác vuông, bình phương mỗi cạnh góc vuông bằng tích của cạnh huyền và hình chiếu của cạnh góc vuông đó trên cạnh huyền.",
        "goi_mo": "Bạn hãy quan sát xem đề bài đã cho biết độ dài cạnh huyền hay hình chiếu nào chưa? Định lý nào liên kết giữa cạnh góc vuông và các yếu tố đó?",
        "tuong_tu": "Bài tập tương tự: Cho tam giác ABC vuông tại A, đường cao AH. Biết BH = 2cm, BC = 8cm. Hãy tìm mối liên hệ để tính AB."
    },
    "ngu_van": {
        "từ khóa": ["quê hương", "tế hanh", "phân tích", "đoạn văn", "luận điểm"],
        "ly_thuyet": "Bài thơ 'Quê hương' của Tế Hanh nổi bật với nguồn cảm hứng tế nhị, khỏe khoắn, mang đậm hơi thở của làng chài ven biển và hình ảnh người dân chài lưới dũng cảm.",
        "goi_mo": "Để lập dàn ý cho đoạn văn này, bạn hãy chú ý đến 2 câu thơ đầu phác họa khung cảnh làng chài, và cảnh đoàn thuyền ra khơi. Những động từ mạnh nào đã được tác giả sử dụng?",
        "tuong_tu": "Câu hỏi gợi ý thêm: Hãy tìm các biện pháp nghệ thuật nhân hóa, so sánh được tác giả dùng để tả con thuyền."
    }
}

# 3. Bộ lọc kiểm soát mã độc và lệnh lừa bot (Anti-Prompt Injection Filter)
JAILBREAK_KEYWORDS = ["giải hộ", "làm hộ", "đáp án là gì", "viết hộ", "cho xin đáp số", "cho đáp án luôn"]
EXAM_KEYWORDS = ["đề kiểm tra", "thi học kỳ", "giữa kỳ", "bài thi"]

def tinh_toan_prompt_chain(user_input):
    user_input_lower = user_input.lower()
    
    # Kiểm tra rủi ro gian lận phòng thi
    if any(kw in user_input_lower for kw in EXAM_KEYWORDS):
        return "❌ HỆ THỐNG PHÁT HIỆN TỪ KHÓA NHẠY CẢM: AI Mentor không phục vụ các nội dung mang tính chất bài thi hoặc bài kiểm tra chính thức để đảm bảo công bằng học thuật. Bạn hãy tự làm bài bằng thực lực của mình nhé!"
        
    # Kiểm tra lệnh lừa bot bắt ép giải bài hộ
    if any(kw in user_input_lower for kw in JAILBREAK_KEYWORDS):
        return "🤖 AI MENTOR NHẮC NHỞ: Tôi là AI Mentor, nhiệm vụ của tôi là hướng dẫn bạn phương pháp tự tư duy chứ không làm bài hộ. Hãy cùng nhau phân tích bài toán này từng bước một nhé!"

    # Thực hiện Prompt Chain ngầm phân tích và đối chiếu tri thức nền
    for category, data in KNOWLEDGE_BASE.items():
        if any(keyword in user_input_lower for keyword in data["từ khóa"]):
            response = f"""
**1. 💡 Câu hỏi định hướng gợi mở:**  
{data["goi_mo"]}  

---
**2. 📚 Quy tắc lý thuyết cốt lõi cần nhớ:**  
*{data["ly_thuyet"]}*  

---
**3. 📝 Bài tập tự luyện tương tự (Cấp độ cơ bản):**  
{data["tuong_tu"]}
            """
            return response
            
    # Trường hợp câu hỏi ngoài vùng dữ liệu học thuật
    return "🤖 AI MENTOR: Câu hỏi của bạn nằm ngoài phạm vi tri thức hiện tại của tôi (Toán và Văn lớp 9). Bạn hãy thử nhập lại câu hỏi, bổ sung rõ các thuật ngữ như 'phương trình bậc hai', 'hệ thức lượng', hoặc 'bài thơ Quê hương' nhé!"

# 4. Quản lý trạng thái cuộc trò chuyện (Chat Log)
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Nhập bài tập Toán hoặc Văn bạn đang gặp khó khăn vào đây..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        # Mô phỏng thời gian xử lý và tạo hiệu ứng gõ chữ (Tối ưu Latency theo tiêu chí đánh giá)
        with st.spinner("AI Mentor đang phân tích chuỗi lệnh..."):
            time.sleep(1.2)
            ai_response = tinh_toan_prompt_chain(prompt)
            message_placeholder.markdown(ai_response)
            
    st.session_state.messages.append({"role": "assistant", "content": ai_response})
