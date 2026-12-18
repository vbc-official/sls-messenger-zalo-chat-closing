#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="181"
SKILL_SLUG="sls-messenger-zalo-chat-closing"
REPO_URL="https://github.com/vbc-official/sls-messenger-zalo-chat-closing.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin sản phẩm/dịch vụ & Bảng giá" "SKU, phân loại, công dụng nổi bật, giá niêm yết, chương trình khuyến mãi hiện hành và phí giao hàng."
  printf '  - %s: %s\n' "Nguồn tin nhắn đầu vào" "Khách nhắn từ bài viết nào (quảng cáo, livestream, tìm kiếm tự nhiên) để thiết kế câu chào khớp ngữ cảnh."
  printf '  - %s: %s\n' "Thư viện tài nguyên trực quan" "Ảnh thật sản phẩm, video ngắn 15-30 giây, ảnh feedback/review của khách hàng cũ, chứng nhận chất lượng."
  printf '  - %s: %s\n' "Câu hỏi thường gặp & Rào cản mua" "Top 5 băn khoăn của khách (giá cao, sợ không hợp, phí ship, thời gian giao, bảo hành)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Sơ đồ luồng kịch bản Chat 5 bước cho Messenger và Zalo OA/cá nhân."
  printf '%s\n' "2. [ ] Bộ 15+ mẫu tin nhắn nhanh (Quick Replies) cho từng tình huống: Chào hỏi, Khai thác, Báo giá, Xử lý chê đắt, Chốt đơn, Nhắc đơn."
  printf '%s\n' "3. [ ] Bộ quy tắc gắn thẻ (Tagging) khách hàng trên phần mềm quản lý chat."
  printf '%s\n' "4. [ ] Bảng KPI theo dõi đội Chat Sale: Thời gian phản hồi đầu tiên (FRT), Tỷ lệ lấy được SĐT, Tỷ lệ chốt đơn (CR)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
