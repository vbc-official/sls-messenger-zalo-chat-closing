#!/usr/bin/env python3
"""Python runner and input validator for sls-messenger-zalo-chat-closing."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "181",
  "slug": "sls-messenger-zalo-chat-closing",
  "title": "Kịch bản tư vấn và chốt đơn qua tin nhắn Facebook Messenger và Zalo",
  "description": "Thiết kế quy trình và bộ kịch bản chốt đơn qua tin nhắn Facebook Messenger, Zalo OA và Zalo cá nhân theo hành trình tâm lý khách hàng B2C/SMB: phản hồi nhanh dưới 3 phút, khai thác nhu cầu, gửi bằng chứng trực quan, xử lý băn khoăn và chốt đơn tự nhiên.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin sản phẩm/dịch vụ & Bảng giá",
      "detail": "SKU, phân loại, công dụng nổi bật, giá niêm yết, chương trình khuyến mãi hiện hành và phí giao hàng."
    },
    {
      "field": "Nguồn tin nhắn đầu vào",
      "detail": "Khách nhắn từ bài viết nào (quảng cáo, livestream, tìm kiếm tự nhiên) để thiết kế câu chào khớp ngữ cảnh."
    },
    {
      "field": "Thư viện tài nguyên trực quan",
      "detail": "Ảnh thật sản phẩm, video ngắn 15-30 giây, ảnh feedback/review của khách hàng cũ, chứng nhận chất lượng."
    },
    {
      "field": "Câu hỏi thường gặp & Rào cản mua",
      "detail": "Top 5 băn khoăn của khách (giá cao, sợ không hợp, phí ship, thời gian giao, bảo hành)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết lập tốc độ phản hồi và lời chào mở khóa hội thoại",
      "actions": [
        "Cài đặt tin nhắn chào tự động khớp đúng nội dung quảng cáo trong 30 giây đầu, sau đó nhân viên tiếp nhận chậm nhất trong 3-5 phút.",
        "Kết thúc câu chào bằng 1 câu hỏi lựa chọn đơn giản (tránh hỏi quá rộng) để kích thích khách hàng trả lời ngay."
      ]
    },
    {
      "stepTitle": "Khai thác nhu cầu nhanh và tư vấn đúng trọng tâm",
      "actions": [
        "Đặt tối đa 2-3 câu hỏi ngắn về nhu cầu, tình trạng hiện tại hoặc ngân sách trước khi gửi bảng giá.",
        "Chia nhỏ tin nhắn (2-3 dòng mỗi bong bóng chat, dùng ngắt dòng rõ ràng), tuyệt đối không gửi một khối văn bản dài kín màn hình điện thoại."
      ]
    },
    {
      "stepTitle": "Trình bày giải pháp, neo giá trị và gửi bằng chứng xã hội",
      "actions": [
        "Giới thiệu gói/sản phẩm phù hợp nhất với nhu cầu vừa khai thác, giải thích lợi ích cụ thể thay vì chỉ liệt kê thông số.",
        "Gửi kèm 1-2 ảnh thật hoặc feedback khách hàng tương tự ngay sau khi báo giá để củng cố niềm tin."
      ]
    },
    {
      "stepTitle": "Xử lý băn khoăn và chốt đơn chủ động (Assumptive Close)",
      "actions": [
        "Khi khách hỏi về giá hoặc lưỡng lự, nhấn mạnh ưu đãi có thời hạn hoặc gợi ý combo tiết kiệm, kèm cam kết đổi trả/bảo hành minh bạch.",
        "Sử dụng câu chốt lựa chọn (ví dụ: 'Anh/chị lấy màu X hay màu Y để em lên đơn giao trong hôm nay ạ?') và xin thông tin nhận hàng (Tên, SĐT, Địa chỉ)."
      ]
    },
    {
      "stepTitle": "Xác nhận đơn hàng và nuôi dưỡng khách chưa chốt",
      "actions": [
        "Gửi tin nhắn tóm tắt đơn hàng đầy đủ (tên sản phẩm, tổng tiền gồm ship, thời gian dự kiến giao) để tránh hoàn đơn.",
        "Gắn thẻ phân loại khách hàng (Đã chốt, Đang cân nhắc, Hỏi giá) và thiết lập lịch nhắc lại sau 24h hoặc 3 ngày bằng mẫu tin nhắn quan tâm tự nhiên."
      ]
    }
  ],
  "rules": [
    "Tốc độ vàng phản hồi Inbox: Phản hồi trong <= 3 phút giúp tỷ lệ chuyển đổi cao gấp 3-5 lần so với phản hồi sau 30 phút.",
    "Quy tắc 3-3-1 trong Chat: Tối đa 3 dòng mỗi tin nhắn, gửi liên tiếp tối đa 3 bong bóng chat ngắn, luôn kết thúc bằng 1 câu hỏi dẫn dắt.",
    "Minh bạch chốt đơn: Luôn báo rõ tổng số tiền thanh toán (đã gồm hay chưa gồm phí ship, VAT) trước khi lên đơn để giữ tỷ lệ giao hàng thành công >= 90%."
  ],
  "pitfalls": [
    "Khách vừa hỏi 'Giá bao nhiêu shop?' liền ném nguyên bảng giá không lời dẫn, khiến khách xem xong im lặng mãi mãi.",
    "Gửi một đoạn văn dài 15-20 dòng khiến khách ngại đọc trên màn hình điện thoại.",
    "Bỏ quên khách hàng sau khi báo giá mà không có kịch bản hỏi thăm lại sau 24 giờ."
  ],
  "checklist": [
    "Sơ đồ luồng kịch bản Chat 5 bước cho Messenger và Zalo OA/cá nhân.",
    "Bộ 15+ mẫu tin nhắn nhanh (Quick Replies) cho từng tình huống: Chào hỏi, Khai thác, Báo giá, Xử lý chê đắt, Chốt đơn, Nhắc đơn.",
    "Bộ quy tắc gắn thẻ (Tagging) khách hàng trên phần mềm quản lý chat.",
    "Bảng KPI theo dõi đội Chat Sale: Thời gian phản hồi đầu tiên (FRT), Tỷ lệ lấy được SĐT, Tỷ lệ chốt đơn (CR)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
