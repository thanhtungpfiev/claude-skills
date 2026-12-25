---
name: raw-to-note
description: >
  Biến một khối dữ liệu thô — chat Teams dán vào note, tài liệu web/Confluence
  copy về, transcript Udemy/YouTube, hoặc file thô rời (.txt/.srt/.vtt/.md) —
  thành note kiến thức viết lại theo khuôn vault, rồi xoá bản thô. Dùng khi
  người dùng nói "dọn chỗ này", "chắt lọc đoạn này", "tôi vừa dán transcript
  vào", "biến đống này thành note", "làm gọn đoạn paste", "note hoá cái này";
  hoặc khi thấy trong một note có khối còn nguyên timestamp, tên người nói,
  breadcrumb điều hướng, nút "Edit this page", hay câu vỡ kiểu speech-to-text.
---

# Chắt lọc dữ liệu thô thành note

Bản thô **bị xoá hẳn** sau khi chắt lọc — note chỉ giữ lại phần đã viết lại cộng
một dòng nguồn. Điều đó làm mọi thứ bỏ sót thành mất vĩnh viễn, và nó quyết định
toàn bộ trình tự của skill này:

> **chốt nguồn → chọn note đích → viết → kiểm → mới xoá thô**

Đảo thứ tự, hay gộp bước cuối vào bước viết, là cách duy nhất để mất dữ liệu ở
đây. Không có bước nào tốn thời gian, chỉ có bước bị bỏ.

## Bốn luật cứng

1. **Chưa chốt được định danh nguồn thì chưa xoá dòng thô nào.** Xem Bước 0.
2. **Chỉ xoá thô sau khi note đích đã ghi xong và đọc lại một lượt.** Không xoá
   "dọn đường" trước cho dễ nhìn.
3. **Không tự sửa thứ nghe/đọc không rõ.** Đánh `❓` và để nguyên chữ như nguồn.
   Xem Bước 4.
4. **Kiểm được thì kiểm, đừng chép nguyên.** Đường dẫn, tên file, tên repo, số
   dòng — nếu có cách mở thứ thật (repo trên Bitbucket, trang web, thư mục trên
   máy) thì đối chiếu trước khi ghi. Nguồn viết sai thì **ghi theo thực tế và
   nói ra chỗ lệch**; không có cách kiểm thì mới `❓`.

Luật 3 và 4 không đá nhau: 3 cấm sửa **theo trí nhớ**, 4 buộc sửa **theo bằng
chứng vừa mở ra xem**. Ranh giới là bạn có mở thứ thật ra hay không.

## Ít lượt thôi — mỗi lượt đọc lại cả phiên

Thứ ngốn token ở đây không phải độ dài note mà là **số lượt gọi tool**: mỗi lượt
nạp lại toàn bộ hội thoại, kể cả khối thô vừa đọc.

- **Đọc khối thô đúng một lần, trọn vẹn.** Nó đã nằm trong context rồi, đừng mở
  lại từng đoạn. Chỉ đọc tiếp khi lần đầu bị cắt giữa chừng.
- **Gộp lệnh không phụ thuộc nhau vào một lượt** — tìm note, liệt kê thư mục, đối
  chiếu nhiều đường dẫn.
- **Ghi note một lần cho trọn**, đừng ghi khung rồi điền dần từng mục.
- **Không gọi subagent.** Nó phải đọc lại khối thô từ đầu, và bản tóm tắt nó trả
  về làm rơi đúng những chi tiết skill này sinh ra để giữ.

Tiết kiệm lượt, **không tiết kiệm bước**: bốn luật cứng và thứ tự ở trên giữ nguyên.

## Bước 0 — Nguồn này tra ngược bằng gì?

Trước khi đọc nội dung, trả lời: *sáu tháng nữa muốn xem lại câu gốc thì mở cái
gì?* Định danh tối thiểu theo từng loại:

| Nguồn | Định danh tối thiểu |
|---|---|
| Chat Teams | Link tin nhắn (chuột phải → *Copy link*). Không lấy được thì: tên kênh/nhóm + ngày + người nói |
| Trang web, Confluence/Docupedia | URL đầy đủ **+ ngày truy cập** — trang nội bộ bị sửa liên tục, URL không kèm ngày là nguồn nửa vời |
| Udemy, YouTube | Tên khoá + số và tên bài + mốc phút cho những ý quan trọng |
| File rời | Tên file gốc + nó từ đâu ra (ai gửi, tải ở đâu) |

**Không đủ định danh thì hỏi người dùng, đừng xoá và đừng tự bịa URL.** Một link
đoán chừng còn tệ hơn không có link: nó trông như đã kiểm chứng.

## Bước 1 — Loại nguồn quyết định cái gì là rác

Ba loại hay gặp. Cột thứ ba là phần dễ mất nhất, đọc kỹ trước khi cắt:

| Loại | Rác — cắt sạch | Giữ bằng mọi giá |
|---|---|---|
| **Chat Teams** | Dòng tên + timestamp, "Reacted with 👍", "1 reply", "Edited", chữ ký, phần quote lồng lặp lại nội dung đã có ở trên.<br>**Ký tự vô hình**: Teams dán kèm non-breaking space (`U+00A0`) lẫn giữa các từ thường — nhìn y hệt dấu cách, nhưng mọi lệnh grep/khớp chuỗi trượt qua nó mà không báo gì. Xem Bước 5 | **Ai** chốt quyết định — quyết định của người khác là dữ kiện có chủ thể, viết trống chủ ngữ là biến nó thành ý kiến của chính bạn.<br>Mọi lệnh, đường dẫn, tên biến, số hiệu ticket nguyên văn.<br>Câu hỏi chưa được trả lời — ghi lại kèm `❓`, đó là việc còn treo |
| **Transcript Udemy/YouTube** | Timestamp đầu dòng, từ đệm ("okay so", "right"), câu lặp lại y hệt, câu chào/quảng cáo khoá học | Tên API, tên lệnh, tên file hiện trên màn hình — **speech-to-text sai chính những chỗ này** (`flutter pub get` ra "flutter pop get"). Nghi ngờ thì `❓`, tuyệt đối không "sửa cho đúng" theo trí nhớ.<br>Thứ tự các bước trong demo — đó chính là nội dung |
| **Web / Confluence / Docupedia** | Breadcrumb điều hướng, "Edit this page", "Last modified by", menu bên, footer, nút Export | Bảng — copy từ web hay vỡ cột; dựng lại bảng Markdown đủ cột **và** dòng ngăn cách `\|---\|`.<br>Link tương đối (`/display/SET/...`) — nối lại thành URL tuyệt đối, không thì nó gãy ngay khi rời trang gốc |

### Viết sâu tới đâu

Bảng trên nói cái gì không được làm rơi. Còn note dài hay ngắn thì tùy hai câu hỏi:
bản gốc **còn mở lại được không**, và người đọc cần **nắm ý hay cần học**.

| Nguồn | Độ sâu |
|---|---|
| **Còn mở lại được** — video YouTube, bài web công khai | Chỉ giữ ý cốt yếu, kèm mốc phút hoặc link. Bỏ tiểu sử, chuyện bên lề, ví dụ phụ: ai cần thì mở bản gốc |
| **Khó hoặc không lấy lại được** — chat Teams, trang nội bộ, file rời | Giữ đủ chi tiết. Bỏ sót ở đây là mất hẳn |
| **Học theo bài** — khoá học, sách | Viết đủ sâu để học lại được từ note, dù bản gốc vẫn còn |

Người dùng nói rõ muốn ngắn hay kỹ thì theo người dùng. Cô đọng là bỏ bớt ý phụ,
**không phải** bỏ định danh nguồn, dấu `❓` hay chủ thể của một quyết định.

## Bước 2 — Chọn note đích, và nói ra trước khi ghi

1. Tìm trong vault xem chủ đề này đã có note chưa — **một lệnh** vừa grep mọi tên
   khái niệm chính, vừa liệt kê thư mục kiến thức của project đang làm.
2. **Có note rồi** → gộp vào đúng mục của nó, đừng tạo note thứ hai cùng chủ đề.
   Hai note cùng nói một thứ chắc chắn lệch nhau sau vài lần sửa.
3. **Chưa có** → note mới, đặt cùng thư mục với các note cùng loại.
4. **Nói cho người dùng biết đã chọn gì và vì sao, trước khi ghi** — một câu là
   đủ. Đây là quyết định dễ sai nhất và rẻ nhất để sửa nếu sai sớm.

## Bước 3 — Khuôn note lấy từ note anh em, không tự sáng tác

Mở **một note cùng thư mục** — gộp vào note có sẵn thì chính note đó là khuôn, khỏi
mở thêm — và bám theo: dòng breadcrumb đầu file, kiểu heading
(có emoji hay không), thứ tự các mục, mục `## 🔗 Liên quan` cuối file. Vault đã
có kiểu của nó rồi; một note lạc khuôn đọc như note đi mượn.

Note anh em là mẫu về **bố cục**, không phải về độ dày. Nó dày đặc không có nghĩa là
note mới cũng phải vậy: độ sâu đã chốt ở Bước 1.

**Viết để đọc liền mạch:**

- Mở đầu bằng một hai câu nói ý chính của cả nguồn, đọc riêng đoạn đó cũng hiểu.
- Mỗi mục một ý. Gom theo ý, đừng đi lần lượt theo từng đoạn của nguồn.
- Viết câu trọn vẹn, câu sau nối câu trước. Chuỗi mẩu câu cụt đọc rất trúc trắc, dù
  đủ thông tin.
- Đừng nói một ý hai lần, ví dụ vừa có mục "Điểm trọng yếu" vừa lặp lại ở từng mục.

Các bước thao tác, lệnh và số liệu thì vẫn để dạng danh sách hoặc bảng.

**Quy ước trình bày:**

- Mọi liệt kê áp skill [[list-formatting]] — nối ngang bằng `·`, xuống bullet,
  hay `<br>` trong ô bảng, theo luật ở đó chứ không theo cảm tính.
- Thuật ngữ viết song ngữ `english (tiếng việt)` ở lần xuất hiện đầu.
- Liên kết ra note đã có bằng `[[wikilink]]`. Link tới note **chưa tồn tại** thì
  được, nhưng phải nói ra ở phần báo cáo — nó là ghi chú "còn phải viết", không
  phải lỗi, nhưng cũng không phải thứ để người dùng tự phát hiện.

## Bước 4 — Lời nguồn và lời mình không được lẫn vào nhau

| Loại nội dung | Viết thế nào |
|---|---|
| Suy ra từ nguồn | Văn thường, không đánh dấu gì |
| Bổ sung ngoài nguồn (giải thích, bối cảnh, định nghĩa nguồn cho là ai cũng biết) | Callout gập sẵn `> [!info]- Ngoài nguồn` — hoặc `*(ngoài nguồn)*` nếu chỉ một cụm ngắn |
| Nguồn nói mơ hồ, nghe không rõ, mâu thuẫn | `❓` ngay tại chỗ, kèm nguyên văn chỗ ngờ |

Được phép bổ sung, nhưng **không được để phần bổ sung trông giống lời nguồn**.
Bản thô đã xoá — sau này không còn cách nào phân biệt ngoài dấu vừa đánh.

## Bước 5 — Kiểm, rồi mới xoá thô

Phần máy kiểm được chạy **một lệnh**, sau khi đã ghi xong note (script nằm trong
thư mục của skill này):

```bash
python scripts/verify_note.py "<note đích.md>" --raw "<file thô>" --vault "<gốc vault>"
```

Khối thô nằm ngay trong note đích thì bỏ `--raw`; mọi thứ báo ở những dòng thuộc
khối thô là đương nhiên, chỉ xét các dòng ngoài nó. Không phải vault thì bỏ `--vault`.

- **LỖI** — sửa hết trong một lần rồi chạy lại. Gồm bảng thiếu dòng ngăn cách, bảng
  bị dòng trống cắt đôi (đọc file raw vẫn thẳng hàng, mở Obsidian mới vỡ), và
  `U+00A0` trong note đích.
- **BẢN THÔ** — không cần sửa; `U+00A0` ở đó nghĩa là lệnh khớp chuỗi trên khối
  này sẽ trượt, nên hãy xoá theo số dòng.
- **XEM LẠI** — sót một timestamp thường là còn sót cả đoạn quanh nó. Mốc phút
  trong dòng nguồn thì hợp lệ.
- **❓ CÒN TREO** và **WIKILINK** — chép vào báo cáo cuối.

Phần máy không kiểm được, tự rà trong **một lượt đọc lại note đích**:

- [ ] **Dòng nguồn có mặt**, đúng định danh chốt ở Bước 0.
- [ ] **Đường dẫn, tên file, tên repo đã đối chiếu với thứ thật** (luật cứng 4).
      Chỗ nào chưa mở ra xem được thì phải còn `❓` — không có `❓` nghĩa là bạn
      đang khẳng định đã kiểm.
- [ ] **Đủ ý theo độ sâu ở Bước 1, và hiểu được** với người chưa biết gì — chỗ nào
      thiếu thì bản thô còn đó để mở lại, sau khi xoá thì không.
- [ ] **Đọc liền mạch** — gặp chỗ phải đọc lại mới hiểu thì viết lại chỗ đó.

Script hết LỖI (ngoài khối thô) và xong bốn mục trên mới xoá khối thô. Rồi **báo lại**: viết vào note
nào, thêm mục gì, những `❓` nào còn treo, những `[[wikilink]]` nào trỏ note chưa tồn tại.

## Red flags — dừng lại nếu bắt gặp mình đang nghĩ thế này

| Ý nghĩ | Thực tế |
|---|---|
| "Xoá bớt rác trước cho dễ đọc rồi viết sau" | Đó là xoá trước khi có bản thay thế. Viết xong mới xoá. |
| "Link nguồn chắc là cái URL này" | Chắc là ≠ đúng. Hỏi. |
| "Chỗ này nó nói nhầm, sửa lại cho đúng" | Bạn đang sửa theo trí nhớ của mình, không theo nguồn. `❓`. |
| "Đường dẫn thì cứ chép y nguyên là an toàn nhất" | Chép y nguyên một đường dẫn sai tạo ra note trông chuẩn mà làm theo là hỏng. Mở repo ra đối chiếu (luật cứng 4). |
| "Grep không thấy gì, chắc sạch rồi" | Ký tự vô hình dán từ Teams làm grep trượt êm ru. Chạy `verify_note.py`. |
| "Ai nói câu này không quan trọng" | Với một quyết định thì chủ thể *là* nội dung. |
| "Đoạn này chỉ là chào hỏi, cắt cả cụm cho nhanh" | Câu chốt hay nằm lẫn trong đoạn tán gẫu. Đọc hết rồi mới cắt. |
| "Note kia cũng nói về cái này, nhưng tạo note mới gọn hơn" | Hai note cùng chủ đề rồi sẽ lệch nhau. Gộp. |
| "Video này có nhiều chi tiết hay, giữ hết cho chắc" | Bản gốc vẫn mở lại được. Note nhồi đủ thứ thì không ai đọc. Giữ ý cốt yếu và mốc phút. |
| "Chủ đề này tôi biết, viết thẳng cho đầy đủ" | Thành ra lời mình đội lốt lời nguồn. Callout *Ngoài nguồn*. |

## Khi kho note không phải vault Obsidian

Phần dùng được ở mọi nơi là Bước 0, 1, 4, 5 — chốt nguồn, biết cái gì là rác,
tách lời nguồn khỏi lời mình, kiểm trước khi xoá. Riêng `[[wikilink]]`, callout
`> [!info]`, và cách chọn note đích theo thư mục là đặc thù Obsidian: gặp repo
markdown thường thì đổi sang link tương đối và blockquote thường, giữ nguyên
phần còn lại.

Quy ước riêng của từng vault — đặt note ở đâu, breadcrumb viết thế nào, ngôn ngữ
note — thuộc về `CLAUDE.md` của repo đó, không thuộc skill này.
