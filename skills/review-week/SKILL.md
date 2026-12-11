---
name: review-week
description: >
  Review một tuần đã qua từ file tuần dạng checkbox — so kế hoạch với việc đã
  tick, chỉ ra chỗ trễ và quá tải — rồi tổ chức buổi hỏi đáp: soạn câu hỏi từ
  chính các note người dùng viết hoặc sửa trong tuần, hỏi từng nhóm, chấm theo
  note, ghi đáp án kèm link đọc lại và đánh dấu câu 🔁 để hỏi lại tuần sau. Dùng
  khi người dùng nói "review tuần", "hỏi tôi đi", "kiểm tra kiến thức tuần này",
  "tuần này làm được gì", "buổi review thứ Sáu", "weekly review", hoặc tới việc
  "Review tuần" trong file tuần. KHÔNG dùng để lập kế hoạch tuần mới — việc đó
  là `plan-week`.
---

# Review tuần và hỏi đáp

Review có hai nửa, làm theo thứ tự này:

1. **Nhìn việc:** đã làm ra gì, trễ ở đâu, lịch có quá tải không. Nửa này nhanh,
   dựa trên checkbox.
2. **Hỏi đáp:** người dùng trả lời mà **không mở note**. Tự nhớ ra đáp án giúp nhớ
   lâu hơn hẳn đọc lại, và câu không trả lời được thì lộ ra chỗ hổng thật. Đây là
   nửa chính.

## Quy ước riêng của repo

Số câu, cách chia mạch chính/phụ, thời lượng, ngày review và nơi ghi kết quả nằm
ở mục **"Kế hoạch tuần"** trong `CLAUDE.md` của repo (thường trỏ sang một note
luật review). Đọc trước; khi lệch với file này thì nó thắng.

## Nửa 1 — nhìn việc

Đọc file tuần này và **các file tuần trước đó** (pull trước, người dùng có thể đã
tick ở máy khác). Tính bằng script đọc checkbox, đừng đếm bằng mắt. Mỗi dòng việc
có `⏳` (ngày làm), `✅` (ngày xong) và nằm dưới heading ngày định làm.

Bộ số liệu, đủ cả, theo đúng thứ tự:

| Số liệu | Cách tính |
|---|---|
| Tổng · đã xong · chưa xong · tỷ lệ % | Đếm `- [ ]` và `- [x]` trong `## ✅ Việc trong tuần` |
| Xếp loại | ≥ 85% xuất sắc · ≥ 65% tốt · ≥ 40% tạm ổn · dưới đó cần cố gắng |
| So với tuần trước | Chênh lệch điểm % |
| Xu hướng | Tỷ lệ % của 5 tuần gần nhất, một bảng nhỏ |
| Ngày hiệu quả nhất | Ngày có nhiều việc xong nhất, theo `✅` |
| Mạch cần chú ý | Mạch (chữ trước dấu `:`) có tỷ lệ xong thấp nhất |
| Việc trễ và việc dời | `✅` sau heading ngày · `⏳` lệch heading · chưa xong mà `⏳` đã qua |
| Quá tải | Ngày có nhiều hơn số việc tối đa |

Việc giải trí đếm riêng, không gộp vào tỷ lệ.

Trình bày ngắn gọn rồi **hỏi người dùng lý do** ở chỗ trễ. Lý do (bận việc công
ty, việc quá to, mất hứng) quyết định tuần sau sửa thế nào; con số thì không.

## Nửa 2 — hỏi đáp

### Soạn câu hỏi

- **Nguồn:** chỉ các note người dùng **thật sự học** trong tuần. Lấy danh sách
  bằng `git log --since=<thứ Hai> --name-only` giao với các mạch có việc đã tick.
  Note Claude chắt lọc sẵn mà người dùng chưa học thì bỏ.
- **Số câu theo mạch:** mạch chính (học từ 2 buổi trở lên) nhiều câu hơn mạch phụ,
  đúng con số repo quy định.
- **Trộn ba loại** trong mỗi mạch: nhớ lại khái niệm · giải thích vì sao · áp vào
  việc thật của người dùng (bug đang gặp, project đang làm).
- **Câu 🔁 từ tuần trước** hỏi lại trước, trộn vào đúng mạch của nó.
- Mỗi câu phải **có đáp án nằm trong note**, để chấm được mà không cần ý kiến riêng.

### Hỏi

- Hỏi **từng nhóm** (một mạch mỗi lượt), không đổ hết 25 câu một lần.
- Chấm sau mỗi nhóm: ✅ đủ ý · 🟡 thiếu ý · ❌ sai hoặc không nhớ. Nói rõ thiếu ý
  nào, trích đúng câu trong note.
- Người dùng nói "bỏ nhóm này" thì bỏ, ghi lý do và ngày dời.

### Ghi kết quả

Ghi vào mục review của **chính file tuần đó**, gồm hai phần theo thứ tự.

**1. Khối `### 📌 Tổng kết tuần`**, để sau xem lại nhanh mà không phải đọc cả file:

```markdown
### 📌 Tổng kết tuần

**Kết quả buổi review <ngày>:** số câu, đúng / một phần / sai, nhóm nào bỏ và vì sao.

**Việc:** xong X/Y, đạt Z% (xếp loại), so với tuần trước; việc trễ kèm lý do người dùng nói.

**Đã làm được:**
- <Mạch>: … (rút từ các ghi chú "Đã làm")

**Kiến thức cần lưu ý:**
- **<Ý>:** một hai câu, rồi `Xem [[Note#Heading|nhãn]]` (rút từ note, không theo trí nhớ)

**5 phút cuối:**
1. …

**Câu cần hỏi lại tuần sau:** …
```

**2. Mỗi câu hỏi đáp một thẻ gập**, dấu chấm và 🔁 đặt trên tiêu đề thẻ:

```markdown
> [!question]- C3. Ba lý do phải làm lỗi xảy ra lại? 🟡 🔁
> - Đáp: … (rút từ note, không viết theo trí nhớ)
> - Đã trả lời: … (thiếu ý nào)
> - Xem: [[Note#Heading|nhãn]]
```

Thẻ phải **gập** (`-` sau `]`): đáp án để trần ngay dưới câu thì lần hỏi lại sau,
người dùng mở file tuần là thấy đáp án, và buổi review thành chép lại. Câu ✅ chỉ
cần liệt kê số câu. Sau đó:

- Chép các câu 🔁 sang mục review của file tuần kế tiếp nếu file đó đã có; chưa có
  thì `plan-week` sẽ chép khi lập.
- **Kiểm wikilink**: mọi `[[note#heading]]` trong mục vừa ghi phải trỏ heading có
  thật.

### 5 phút cuối

Hỏi những câu tổng kết mà repo quy định (đã làm ra gì, lịch có quá tải không, …),
ghi câu trả lời ngắn vào file tuần. Bài học dài hạn thì đề xuất chuyển sang note
lộ trình, đừng để chìm trong file tuần.

## Những kiểu nên tránh

- **Hỏi theo trí nhớ của Claude về chủ đề.** Câu hỏi và đáp án phải từ note của
  người dùng, nếu không thì chấm theo chuẩn người dùng chưa từng học.
- **Chấm dễ.** "Gần đúng" mà thiếu ý chính là 🟡, không phải ✅. Câu 🟡 không được
  đánh dấu 🔁 thì chỗ hổng biến mất khỏi hệ thống.
- **Ghi kết quả vào chỗ khác file tuần.** Kết quả nằm ngoài file tuần thì
  `plan-week` không thấy, câu 🔁 không bao giờ được hỏi lại.
- **Nhận câu trả lời chép từ đáp án.** Câu trả lời trùng từng chữ với dòng "Đáp:"
  thì không chấm ✅ — nói thẳng, đề nghị trả lời lại bằng lời của mình; người dùng
  từ chối thì ghi là "không chấm" và giữ 🔁.
