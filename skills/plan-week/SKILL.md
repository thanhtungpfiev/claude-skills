---
name: plan-week
description: >
  Lập kế hoạch một tuần mới thành file tuần dạng checkbox — đọc tuần trước (việc
  chưa tick, việc dời nhiều lần, ghi chú "Đã làm / Còn lại"), lịch khung và giới
  hạn số việc mỗi ngày của repo, việc đã hẹn ngày ở mục "Xa hơn", câu 🔁 cần hỏi
  lại, rồi đề xuất bản nháp cho người dùng duyệt trước khi ghi. Dùng khi người
  dùng nói "lập kế hoạch tuần", "tuần sau làm gì", "gợi ý việc tuần này", "tạo
  file tuần mới", "plan week", hoặc khi tuần đang chạy đã hết mà chưa có file
  tuần kế tiếp. KHÔNG dùng để review hay hỏi đáp cuối tuần — việc đó là
  `review-week`.
---

# Lập kế hoạch tuần

Kế hoạch tuần tốt **không bắt đầu từ trang trắng**. Nó bắt đầu từ tuần vừa qua:
việc nào không xong, việc nào bị dời lần thứ ba (dấu hiệu việc đó sai cỡ hoặc sai
chỗ), mạch nào đang đi tới bài mấy. Skill này gom những thứ đó rồi mới xếp lịch,
để tuần mới nối tiếp tuần cũ thay vì lặp lại một danh sách ước muốn.

## Quy ước riêng của repo

Đường dẫn và luật lịch nằm ở mục **"Kế hoạch tuần"** trong `CLAUDE.md` của repo:
thư mục file tuần, cách đặt tên, note cửa vào, note chứa lịch khung, số việc tối
đa mỗi ngày, ngày nghỉ. **Đọc mục đó trước**; khi nó lệch với file này thì nó
thắng. Repo không có mục đó thì hỏi người dùng, đừng đoán.

## Định dạng file tuần

Mỗi tuần một note, việc là checkbox dưới heading từng ngày:

```markdown
### T2 7/12

- [ ] Debug: luật 4–5 *Divide and Conquer* … ⏳ 2026-12-07
- [x] AI Coder bài 69–70 ⏳ 2026-12-07 ✅ 2026-12-07
    - Đã làm: xong bài 69, bài 70 còn nửa
    - Còn lại: nửa sau bài 70
- [ ] Flutter: thêm chức năng nhỏ (dời từ 5/12) ⏳ 2026-12-09
```

- `⏳ YYYY-MM-DD` là ngày làm, **bắt buộc trên mọi dòng việc**: plugin Tasks của
  Obsidian lọc việc hôm nay / quá hạn theo trường này, vì nó không đọc được ngày
  trong heading. Heading là ngày định làm lúc lập; `⏳` bị đổi (nút ⏩ của Tasks)
  khi việc dời trong tuần. Hai ngày lệch nhau tức là đã dời.
- `✅ YYYY-MM-DD` là ngày xong thật. Tasks tự thêm khi tick.
- Bullet con `Kế hoạch / Đã làm / Còn lại` là tuỳ chọn, nhưng **"Còn lại" là
  nguồn chính** để biết mạch tiếp theo bắt đầu từ đâu.
- Việc dời **sang tuần sau** ghi `(dời từ D/M)`. Đếm chuỗi này qua các tuần, cộng
  số dòng có `⏳` lệch heading, là biết việc nào đang bị né.

## Các bước

1. **Tìm tuần trước và tuần cần lập.** File tuần mới nhất trong thư mục quy ước.
   Tuần cần lập là tuần bắt đầu từ thứ Hai kế tiếp, trừ khi người dùng nói khác.
2. **Gom đầu vào**, đọc thật chứ đừng nhớ theo hội thoại:
   - Việc `- [ ]` chưa tick của tuần trước, kèm số lần đã dời (`(dời từ …)` và
     `⏳` lệch heading).
   - Dòng "Còn lại" và "Đã làm" cuối cùng của từng mạch (bài mấy, chương mấy).
   - Mục "Xa hơn" của tuần trước: việc đã hẹn rơi vào tuần mới.
   - Câu 🔁 cần hỏi lại trong mục review tuần trước.
   - Lịch khung trong note quy ước: mạch nào ngày nào.
   - Mốc chuyển khóa: mạch nào sắp xong thì mạch nào thế chỗ.
3. **Xếp lịch** theo lịch khung, không vượt số việc tối đa mỗi ngày:
   - Việc dời từ tuần trước được ưu tiên vào chỗ trống của **chính mạch đó**,
     không chen thêm thành việc thứ tư.
   - Việc đã dời **từ 2 lần trở lên**: đừng dời lặng lẽ lần nữa. Nêu ra và đề xuất
     chia nhỏ, đổi ngày, hoặc bỏ hẳn.
   - Mỗi việc ghi **đủ cụ thể để biết lúc nào xong**: "bài 71–72", không phải "học
     tiếp".
4. **Đưa bản nháp cho người dùng duyệt trước khi ghi file.** Bảng ngày × việc,
   kèm danh sách việc dời và việc đề xuất bỏ. Người dùng sửa xong mới ghi.
5. **Ghi file tuần mới** theo khuôn của file tuần trước, **mỗi dòng việc có `⏳`**
   đúng ngày của heading: frontmatter, callout tổng
   quan, `## ✅ Việc trong tuần` theo ngày, `### Xa hơn`, mục trong giờ làm nếu
   có, mục review (để trống phần kết quả), chép các câu 🔁 kèm đáp án sang (giữ dạng thẻ gập
   `> [!question]-` để đáp án không lộ), rồi
   `## ⬆️ Lên trên`.
6. **Đăng ký**: trỏ "Tuần đang chạy" trong note cửa vào sang file mới và thêm một
   dòng vào danh sách các tuần. Thiếu bước này là file mồ côi.
7. **Kiểm wikilink**: mọi `[[note#heading]]` trong file mới phải trỏ file và
   heading có thật. Báo số link đã kiểm.

## Những kiểu nên tránh

- **Dời tất cả việc chưa xong sang thứ Hai.** Ngày đầu tuần thành 6 việc, cả tuần
  vỡ từ ngày đầu.
- **Lập từ trí nhớ hội thoại.** File tuần trước là nguồn sự thật; người dùng có
  thể đã tick trên máy khác. Pull trước khi đọc.
- **Ghi file rồi mới hỏi.** Kế hoạch là của người dùng. Bản nháp trước, file sau.
