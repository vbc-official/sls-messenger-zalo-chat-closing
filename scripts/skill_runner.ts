import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
