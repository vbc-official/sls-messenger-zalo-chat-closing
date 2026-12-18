# Kịch bản tư vấn và chốt đơn qua tin nhắn Facebook Messenger và Zalo

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Kho độc lập:** `vbc-official/sls-messenger-zalo-chat-closing` | **Giấy phép:** MIT

Thiết kế quy trình và bộ kịch bản chốt đơn qua tin nhắn Facebook Messenger, Zalo OA và Zalo cá nhân theo hành trình tâm lý khách hàng B2C/SMB: phản hồi nhanh dưới 3 phút, khai thác nhu cầu, gửi bằng chứng trực quan, xử lý băn khoăn và chốt đơn tự nhiên.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kịch bản tư vấn và chốt đơn qua tin nhắn Facebook Messenger và Zalo** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp chạy quảng cáo Facebook/TikTok/Zalo đổ lượng lớn tin nhắn (Inbox) nhưng tỷ lệ chốt đơn (CR) dưới 10-15%.
- Nhân viên trực page/Sale chat chỉ biết báo giá cộc lốc rồi để khách xem xong im lặng (Seen không trả lời).
- Cần chuẩn hóa kịch bản tin nhắn mẫu, bộ ảnh/video minh họa và quy trình bám đuổi đơn hàng rớt trên Pancake, Harasocial, Zalo OA.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `sls-messenger-zalo-chat-closing` để thực hiện: Kịch bản tư vấn và chốt đơn qua tin nhắn Facebook Messenger và Zalo."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kịch bản tư vấn và chốt đơn qua tin nhắn Facebook Messenger và Zalo."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kịch bản tư vấn và chốt đơn qua tin nhắn Facebook Messenger và Zalo."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Chính sách nhắn tin của Meta (quy tắc cửa sổ 24 giờ sau tương tác cuối cùng) và quy định gửi tin nhắn ZNS/Zalo OA của Zalo.
- Nghị định 91/2020/NĐ-CP về gửi tin nhắn quảng cáo và Luật Bảo vệ quyền lợi người tiêu dùng 19/2023/QH15 (minh bạch giá, phí vận chuyển, chính sách đổi trả).
- Mô hình tư vấn qua Chat 5 bước: Chào đón & Bắt nhịp - Khai thác nhu cầu (2-3 câu hỏi) - Đề xuất giải pháp kèm bằng chứng - Xử lý băn khoăn - Chốt đơn & Xác nhận thông tin.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin sản phẩm/dịch vụ & Bảng giá** | SKU, phân loại, công dụng nổi bật, giá niêm yết, chương trình khuyến mãi hiện hành và phí giao hàng. |
| **Nguồn tin nhắn đầu vào** | Khách nhắn từ bài viết nào (quảng cáo, livestream, tìm kiếm tự nhiên) để thiết kế câu chào khớp ngữ cảnh. |
| **Thư viện tài nguyên trực quan** | Ảnh thật sản phẩm, video ngắn 15-30 giây, ảnh feedback/review của khách hàng cũ, chứng nhận chất lượng. |
| **Câu hỏi thường gặp & Rào cản mua** | Top 5 băn khoăn của khách (giá cao, sợ không hợp, phí ship, thời gian giao, bảo hành). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin sản phẩm/dịch vụ & Bảng giá": "<SKU, phân loại, công dụng nổi bật, giá niêm yết,>",
  "Nguồn tin nhắn đầu vào": "<Khách nhắn từ bài viết nào (quảng cáo, livestrea>",
  "Thư viện tài nguyên trực quan": "<Ảnh thật sản phẩm, video ngắn 15-30 giây, ảnh fe>",
  "Câu hỏi thường gặp & Rào cản mua": "<Top 5 băn khoăn của khách (giá cao, sợ không hợp>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thiết lập tốc độ phản hồi và lời chào mở khóa hội thoại
  - Cài đặt tin nhắn chào tự động khớp đúng nội dung quảng cáo trong 30 giây đầu, sau đó nhân viên tiếp nhận chậm nhất trong 3-5 phút.
  - Kết thúc câu chào bằng 1 câu hỏi lựa chọn đơn giản (tránh hỏi quá rộng) để kích thích khách hàng trả lời ngay.

### Bước 2: Khai thác nhu cầu nhanh và tư vấn đúng trọng tâm
  - Đặt tối đa 2-3 câu hỏi ngắn về nhu cầu, tình trạng hiện tại hoặc ngân sách trước khi gửi bảng giá.
  - Chia nhỏ tin nhắn (2-3 dòng mỗi bong bóng chat, dùng ngắt dòng rõ ràng), tuyệt đối không gửi một khối văn bản dài kín màn hình điện thoại.

### Bước 3: Trình bày giải pháp, neo giá trị và gửi bằng chứng xã hội
  - Giới thiệu gói/sản phẩm phù hợp nhất với nhu cầu vừa khai thác, giải thích lợi ích cụ thể thay vì chỉ liệt kê thông số.
  - Gửi kèm 1-2 ảnh thật hoặc feedback khách hàng tương tự ngay sau khi báo giá để củng cố niềm tin.

### Bước 4: Xử lý băn khoăn và chốt đơn chủ động (Assumptive Close)
  - Khi khách hỏi về giá hoặc lưỡng lự, nhấn mạnh ưu đãi có thời hạn hoặc gợi ý combo tiết kiệm, kèm cam kết đổi trả/bảo hành minh bạch.
  - Sử dụng câu chốt lựa chọn (ví dụ: 'Anh/chị lấy màu X hay màu Y để em lên đơn giao trong hôm nay ạ?') và xin thông tin nhận hàng (Tên, SĐT, Địa chỉ).

### Bước 5: Xác nhận đơn hàng và nuôi dưỡng khách chưa chốt
  - Gửi tin nhắn tóm tắt đơn hàng đầy đủ (tên sản phẩm, tổng tiền gồm ship, thời gian dự kiến giao) để tránh hoàn đơn.
  - Gắn thẻ phân loại khách hàng (Đã chốt, Đang cân nhắc, Hỏi giá) và thiết lập lịch nhắc lại sau 24h hoặc 3 ngày bằng mẫu tin nhắn quan tâm tự nhiên.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tốc độ vàng phản hồi Inbox: Phản hồi trong <= 3 phút giúp tỷ lệ chuyển đổi cao gấp 3-5 lần so với phản hồi sau 30 phút.
- Quy tắc 3-3-1 trong Chat: Tối đa 3 dòng mỗi tin nhắn, gửi liên tiếp tối đa 3 bong bóng chat ngắn, luôn kết thúc bằng 1 câu hỏi dẫn dắt.
- Minh bạch chốt đơn: Luôn báo rõ tổng số tiền thanh toán (đã gồm hay chưa gồm phí ship, VAT) trước khi lên đơn để giữ tỷ lệ giao hàng thành công >= 90%.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Khách vừa hỏi 'Giá bao nhiêu shop?' liền ném nguyên bảng giá không lời dẫn, khiến khách xem xong im lặng mãi mãi.
- [!] Gửi một đoạn văn dài 15-20 dòng khiến khách ngại đọc trên màn hình điện thoại.
- [!] Bỏ quên khách hàng sau khi báo giá mà không có kịch bản hỏi thăm lại sau 24 giờ.

### Checklist đầu ra bắt buộc
- [ ] Sơ đồ luồng kịch bản Chat 5 bước cho Messenger và Zalo OA/cá nhân.
- [ ] Bộ 15+ mẫu tin nhắn nhanh (Quick Replies) cho từng tình huống: Chào hỏi, Khai thác, Báo giá, Xử lý chê đắt, Chốt đơn, Nhắc đơn.
- [ ] Bộ quy tắc gắn thẻ (Tagging) khách hàng trên phần mềm quản lý chat.
- [ ] Bảng KPI theo dõi đội Chat Sale: Thời gian phản hồi đầu tiên (FRT), Tỷ lệ lấy được SĐT, Tỷ lệ chốt đơn (CR).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/sls-messenger-zalo-chat-closing.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\sls-messenger-zalo-chat-closing` (Windows) hoặc `~/.gemini/config/plugins/sls-messenger-zalo-chat-closing` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/sls-messenger-zalo-chat-closing/` vào `.agents/skills/sls-messenger-zalo-chat-closing` hoặc `.claude/skills/sls-messenger-zalo-chat-closing`.

### Cấu trúc tệp trong Repository
```text
sls-messenger-zalo-chat-closing/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/sls-messenger-zalo-chat-closing/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
