<#
.SYNOPSIS
PowerShell runner for standalone skill repository sls-messenger-zalo-chat-closing.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/sls-messenger-zalo-chat-closing'
)

$ErrorActionPreference = 'Stop'
$SkillId = '181'
$SkillSlug = 'sls-messenger-zalo-chat-closing'
$RepoUrl = 'https://github.com/vbc-official/sls-messenger-zalo-chat-closing.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin sản phẩm/dịch vụ & Bảng giá'; Detail = 'SKU, phân loại, công dụng nổi bật, giá niêm yết, chương trình khuyến mãi hiện hành và phí giao hàng.' },
    @{ Field = 'Nguồn tin nhắn đầu vào'; Detail = 'Khách nhắn từ bài viết nào (quảng cáo, livestream, tìm kiếm tự nhiên) để thiết kế câu chào khớp ngữ cảnh.' },
    @{ Field = 'Thư viện tài nguyên trực quan'; Detail = 'Ảnh thật sản phẩm, video ngắn 15-30 giây, ảnh feedback/review của khách hàng cũ, chứng nhận chất lượng.' },
    @{ Field = 'Câu hỏi thường gặp & Rào cản mua'; Detail = 'Top 5 băn khoăn của khách (giá cao, sợ không hợp, phí ship, thời gian giao, bảo hành).' }
)
$Checklist = @(
    'Sơ đồ luồng kịch bản Chat 5 bước cho Messenger và Zalo OA/cá nhân.',
    'Bộ 15+ mẫu tin nhắn nhanh (Quick Replies) cho từng tình huống: Chào hỏi, Khai thác, Báo giá, Xử lý chê đắt, Chốt đơn, Nhắc đơn.',
    'Bộ quy tắc gắn thẻ (Tagging) khách hàng trên phần mềm quản lý chat.',
    'Bảng KPI theo dõi đội Chat Sale: Thời gian phản hồi đầu tiên (FRT), Tỷ lệ lấy được SĐT, Tỷ lệ chốt đơn (CR).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kịch bản tư vấn và chốt đơn qua tin nhắn Facebook Messenger và Zalo'
            Category = 'Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
