---
name: debug-log
description: >
  Ghi nhật ký debug cho một bug thật theo mẫu bảy mục — triệu chứng, cách tái
  hiện, bảng giả thuyết → thí nghiệm → kết quả (giữ cả giả thuyết sai), nguyên
  nhân gốc, cách sửa và kiểm chứng, phần nhìn lại theo chín luật của Agans, và
  đầu ra sang PR / gotcha / bài học. Dùng khi người dùng nói "ghi debug log",
  "mở log cho bug này", "đang debug", "bug này lạ quá", "điền debug log",
  "nhìn lại bug vừa sửa", "debug log", hoặc khi bắt đầu điều tra một lỗi mà
  nguyên nhân chưa rõ ngay. KHÔNG dùng để viết PR description hay mục gotcha —
  hai thứ đó *rút ra từ* debug log, theo mẫu riêng của từng repo.
---

# Debug log — ghi quá trình, không chỉ kết quả

PR description và gotcha ghi **kết quả**: bug là gì, sửa thế nào, lần sau tránh
bẫy gì. Chúng cố ý bỏ con đường đi tới đó — PR chỉ được nói điều có trong diff,
gotcha chỉ cần triệu chứng và cách tránh.

Debug log ghi **quá trình**: đã nghi chỗ nào, thử gì, đoán sai ở đâu, mất bao
lâu. Phần đó không nằm trong diff và không ai viết lại được sau vài tuần. Mà đó
chính là phần dạy mình debug nhanh hơn ở bug sau.

## Ba tài liệu, ba câu hỏi

| Tài liệu | Trả lời câu | Người đọc |
|---|---|---|
| **Debug log** | Mình đã điều tra thế nào, lần sau điều tra khác đi ra sao? | Chính mình |
| PR description | Thay đổi này đúng không, ảnh hưởng tới đâu? | Reviewer |
| Gotcha | Bẫy nào cần tránh khi sửa vùng code này? | Người sửa code sau |

Debug log là **nguồn**, hai tài liệu kia **rút ra** từ nó:

| Mục debug log | Sang PR | Sang gotcha |
|---|---|---|
| 1 Triệu chứng · 2 Tái hiện | Background | Symptom |
| 4 Nguyên nhân gốc | Root Cause | Root cause |
| 5 Sửa và kiểm chứng | Solution · Evidence | Fix |
| Giả thuyết còn ❓ ở mục 3 | Limitation | — |
| "Chặn được cả loại lỗi" ở mục 6 | — | Regression risk |
| **3 Nhật ký giả thuyết · 6 Nhìn lại** | **không sang** | **không sang** |

Hai mục in đậm ở dòng cuối là lý do debug log phải tồn tại riêng.

## Mẫu — bảy mục

```markdown
# <Triệu chứng ngắn, viết theo cái người dùng thấy>

**Trạng thái:** đang điều tra | đã sửa | bỏ dở · **Bắt đầu:** YYYY-MM-DD · **Thời gian:** ~2h · **Liên quan:** ticket, PR, commit

## 1. Triệu chứng
- Mong đợi: …
- Thực tế: … (nguyên văn thông báo lỗi / dòng log, không diễn giải)

## 2. Tái hiện
- Môi trường: OS, phiên bản, nhánh @ commit, phần cứng
- Các bước: 1. … 2. … 3. …
- Tỉ lệ: luôn luôn | 3/10 | chưa tái hiện được

## 3. Nhật ký giả thuyết
| # | Giả thuyết | Thí nghiệm | Nếu đúng thì sẽ thấy | Thấy thật | Kết luận |
|---|---|---|---|---|---|
| H1 | … | … | … | … | ❌ loại |
| H2 | … | … | … | … | ✅ |

## 4. Nguyên nhân gốc
- Chỗ lỗi: `file:dòng`, commit gây ra lỗi (nếu tìm được)
- Vì sao lỗi ẩn được tới giờ: không báo lỗi, test không phủ, chỉ hiện trên một nền tảng…

## 5. Sửa và kiểm chứng
- Sửa gì
- Kiểm chứng: bước tái hiện ở mục 2 giờ ra kết quả gì; gỡ bản sửa ra thì lỗi có quay lại không

## 6. Nhìn lại
- Luật Agans đã giúp: …
- Luật Agans đã bỏ qua, và cái giá phải trả: …
- Làm gì thì tìm ra sớm hơn: …
- Chặn được cả loại lỗi này không: test, lint, assert, log tốt hơn

## 7. Đầu ra
- PR: … · Gotcha: … · Bài học tổng quát: … (hoặc "không có")
```

## Năm luật khiến log có ích thay vì chỉ là thủ tục

1. **Viết trong lúc debug, không phải sau khi xong.** Viết sau thì chỉ còn nhớ
   con đường đúng, và mục 3 biến thành một dòng ✅ duy nhất — đúng cái PR đã có.
   Mở file ngay khi xác nhận có bug, ghi mỗi thí nghiệm ngay sau khi chạy.
2. **Ghi "Nếu đúng thì sẽ thấy" *trước* khi chạy thí nghiệm.** Ghi dự đoán sau
   khi đã thấy kết quả thì lúc nào cũng "đúng như dự đoán". Cột này buộc giả
   thuyết phải bác bỏ được — giả thuyết không bác bỏ được thì chưa phải giả
   thuyết, chỉ là cảm giác.
3. **Mục 3 chỉ ghi thêm, không xoá.** Giả thuyết sai đánh ❌ và để nguyên.
   Ngõ cụt là dữ liệu: ba lần liền nghi nhầm cùng một tầng là một thói quen cần
   sửa, và chỉ thấy được khi các dòng ❌ còn đó.
4. **Chưa chắc thì đánh ❓, đừng đoán hộ.** "Thấy thật" ghi điều đã quan sát,
   không ghi điều suy ra. Kết luận chưa đủ chứng cứ để ❓ — khi rút sang PR,
   những dòng này thành `Limitation`.
5. **Mục 6 là bắt buộc, kể cả khi bug dễ.** Bug dễ thì mục 6 ngắn
   ("Make It Fail ngay lần đầu, không cần gì thêm"). Bỏ trống mục 6 là bỏ đúng
   phần duy nhất làm lần debug sau nhanh hơn.

## Chín luật Agans — để điền mục 6

| # | Luật | Câu tự hỏi khi nhìn lại |
|---|---|---|
| 1 | Understand the System | Mình có đọc tài liệu / datasheet / code thật trước khi đoán không? |
| 2 | Make It Fail | Có cách tái hiện chắc chắn trước khi sửa không? |
| 3 | Quit Thinking and Look | Có nhìn dữ liệu thật (log, debugger, đo đạc) hay chỉ suy luận? |
| 4 | Divide and Conquer | Có thu hẹp vùng nghi bằng chia đôi (bisect, tắt bớt) không? |
| 5 | Change One Thing at a Time | Có lúc nào đổi nhiều thứ một lúc rồi không biết cái nào có tác dụng? |
| 6 | Keep an Audit Trail | Log này có được ghi đúng lúc không, hay viết lại theo trí nhớ? |
| 7 | Check the Plug | Đã loại những nguyên nhân hiển nhiên (sai nhánh, chưa build lại, sai file cấu hình) chưa? |
| 8 | Get a Fresh View | Kẹt bao lâu rồi mới hỏi người khác / AI? |
| 9 | If You Didn't Fix It, It Ain't Fixed | Gỡ bản sửa ra thì lỗi có quay lại không? |

## Các bước

### 1. Chọn chỗ lưu

Mặc định `docs/debug-logs/YYYY-MM-DD-<slug>.md` trong repo đang làm, `<slug>`
kebab-case không dấu tả triệu chứng. Repo có quy ước riêng (khai trong
`CLAUDE.md`, hoặc đã có sẵn một thư mục ghi chú bug) thì theo quy ước đó.

**Repo công ty / chứa dữ liệu nhạy cảm:** log giữ trong hệ thống của công ty.
Đừng chép log, tên module, số ticket hay dữ liệu khách hàng sang repo cá nhân —
chỉ được mang ra **bài học tổng quát** ở mục 6, viết lại không còn chi tiết nội bộ.

Log có nên vào git không thì hỏi người dùng nếu repo chưa có quy ước. Đừng lặng
lẽ tạo thư mục lạ trong repo của họ.

### 2. Mở log ngay khi có bug

Điền mục 1–2 và để `Trạng thái: đang điều tra`. Chưa tái hiện được thì ghi
đúng như vậy ở dòng Tỉ lệ — đó là thông tin, không phải chỗ trống.

### 3. Ghi mục 3 theo từng thí nghiệm

Khi Claude cùng debug: mỗi lần chạy một thí nghiệm (đọc log, thêm print, chạy
test, bisect), **ghi dòng giả thuyết vào log trước khi chạy**, điền "Thấy thật"
ngay sau khi chạy. Đừng gom cuối phiên.

### 4. Đóng log

Khi đã sửa và kiểm chứng: điền mục 4–5, rồi mục 6 cùng người dùng — luật nào đã
giúp, luật nào bị bỏ qua là chuyện người debug tự nhận ra, Claude chỉ gợi ý dựa
trên mục 3 (vd. "H1–H3 đều đoán mà chưa nhìn log → bỏ qua luật 3"). Đổi
`Trạng thái`, ghi tổng thời gian.

Bỏ dở cũng là một kết thúc hợp lệ: `Trạng thái: bỏ dở`, mục 6 ghi vì sao dừng
và ai/khi nào nên mở lại.

### 5. Rút đầu ra

Theo bảng ở đầu skill, rút sang PR description / gotcha theo mẫu riêng của repo
đó. Ghi link vào mục 7 để từ PR lần ngược được về log.

### 6. Kiểm trước khi báo xong

Đọc lại và tự kiểm:

- Đủ bảy mục, không còn placeholder `…`.
- Mục 3 có ít nhất một dòng có "Nếu đúng thì sẽ thấy" khác "Thấy thật" — nếu
  dòng nào cũng khớp thì nhiều khả năng log được viết lại sau, nói thẳng điều
  đó với người dùng.
- Mục 6 có ít nhất một luật "đã giúp" hoặc "đã bỏ qua", gọi đúng tên luật.
