# Roadmap Python → AI Systems / Backend AI Engineer

> **Mục tiêu nghề nghiệp (Title):** **AI Engineer** — định vị cụ thể là **Backend AI Engineer** hoặc **AI Systems Engineer** (Kỹ sư phần mềm/hệ thống chuyên xây dựng, đánh giá và vận hành hệ thống AI chạy thật ở môi trường production).
>
> **Lợi thế nền tảng:** Đã có tư duy lập trình từ C/C++, từng học Web (JS/React/Node/Express) và Database (SQL/MongoDB). Không học lại tư duy từ đầu — học bằng cách **ánh xạ từ C++/JS sang Python** và **mỗi ngày code ra một thứ chạy được**.

---

## Trạng thái hiện tại (Progress Tracker)

- **Đang ở:** Giai đoạn 0 – Ôn tập tự lực không gợi ý (`stage0/review_no_hints.py`, trạng thái `[/]`) → chuẩn bị sang Ngày 11–12
- **Lần học gần nhất:** 2026-12-27 (Thử thách tự lực không gợi ý `stage0/review_no_hints.py` + cập nhật `AGENTS.md` bỏ gợi ý cú pháp trong đề bài)
- **Phần đang vướng / cần ôn lại:** Còn 4 lỗi trong `stage0/review_no_hints.py` cần tự sửa dứt điểm 10 phút đầu buổi tới: (1) Python dùng `float` không có `double` (xóa dòng auto-import `from old.lamda import double`), (2) không ép `int(input("Chọn:"))` vì có `'q'`, (3) dùng `score` thay vì `s.score` ở `case "1"` + thêm `try/except` & check `0 <= score <= 10`, (4) tính thống kê `rank`/min/max/avg trong hàm riêng + check list rỗng trước khi chia.
- **Mục tiêu buổi tới:** Sửa dứt điểm & chạy mượt `stage0/review_no_hints.py` (10 phút) → chuyển sang **Ngày 11–12 (`uv`, `ruff`, `python-dotenv`, gọi API bằng `httpx`)**.

### Quy ước đánh dấu
- `[ ]` Chưa học
- `[/]` Đang học / Chưa hiểu hết (học tiếp buổi sau)
- `[x]` Đã hiểu & tự code chạy được
- `[!]` Đã chạy được nhưng còn mơ hồ (AI cần lồng ghép ôn lại ở các buổi sau)

---

## Quy tắc học mỗi ngày (30 phút/ngày)

- **5 phút đầu:** Đọc đúng **1 khái niệm** cần dùng cho hôm nay (không đọc lan man).
- **20 phút giữa:** **Tự gõ code** ra 1 script hoặc 1 tính năng nhỏ chạy được. Dùng AI để hỏi giải thích hoặc review code sau khi tự viết, không copy-paste mù quáng.
- **5 phút cuối:** Chạy kiểm tra, cập nhật `Trạng thái hiện tại` + việc ngày mai làm, rồi `git commit` & `git push` lên `Road-to-AE`.
- *Ngày mệt quá:* Vẫn giữ chuỗi bằng 10–15 phút (sửa 1 bug, refactor 1 hàm, hoặc viết 1 test case).

### Nếu 1 buổi chưa hiểu thì xử lý thế nào?
1. **Không ép phải xong trong 1 ngày:** Đánh dấu mục đó là `[/]` thay vì `[x]`. Một chủ đề khó học 2–3 buổi là hoàn toàn bình thường — tiến độ đo bằng *độ hiểu*, không đo bằng *tốc độ tick*.
2. **Thu nhỏ bài toán (Zoom-in):** Tạm dừng bài tập chính, nhờ AI tách đúng chỗ đang rối thành ví dụ siêu ngắn 5–10 dòng (so sánh trực tiếp với C++) rồi tự gõ chạy thử.
3. **Chốt buổi đúng giờ & nghỉ:** Ghi đúng 1 dòng *"Chưa hiểu chỗ X"* vào mục `Phần đang vướng` rồi tắt máy nghỉ (đừng cố thức khuya nhồi thêm).
4. **Buổi hôm sau:** Mở đầu bằng 10 phút làm lại đúng chỗ vướng hôm qua không nhìn đáp án. Tự gõ lại trơn tru rồi mới đánh dấu `[x]` và sang bài mới.
5. **Quy tắc 2 buổi (Tránh sa lầy):** Nếu sau 2 buổi vẫn thấy quá trừu tượng, đánh dấu `[!]` rồi tạm đi tiếp — khi gặp lại nó trong project thật ở giai đoạn sau sẽ tự hiểu rõ hơn, lúc đó AI sẽ nhắc ôn lại.

---

> *Lưu ý: Quy tắc làm việc của AI Mentor được cấu hình tự động tại [AGENTS.md](./AGENTS.md).*

---

## Giai đoạn 0 (Tuần 1–2): Lấy lại phản xạ Python từ đầu (14 ngày)

*Mục tiêu: Gõ Python tự nhiên không cần tra cú pháp cơ bản, hiểu rõ điểm khác biệt giữa Python và C++.*

### Tuần 1: Cú pháp cốt lõi & Xử lý dữ liệu
- [x] **Ngày 1 – Biến, kiểu dữ liệu, `f-string`, `input/print` & thụt lề** *(thay `{}` và `;` của C++)*
  - *Code ra:* Tool CLI tính chi tiêu / chia tiền nhóm in bảng tóm tắt ra terminal.
- [x] **Ngày 2 – `if / elif / else`, vòng lặp `for`, `while`, `range()`**
  - *Code ra:* Tool kiểm tra độ mạnh mật khẩu (độ dài, chữ hoa, số, ký tự đặc biệt).
- [x] **Ngày 3 – `List` (`std::vector`), `Tuple` & Slicing (`a[1:4]`, `a[-1]`)**
  - *Code ra:* App **To-do list** trên terminal (thêm, xem, đánh dấu xong, xóa).
- [x] **Ngày 4 – `Dictionary` (`unordered_map`) & `Set` (`unordered_set`)**
  - *Code ra:* Script đếm tần suất từ trong 1 đoạn văn bản và in Top 5 từ xuất hiện nhiều nhất.
- [x] **Ngày 5 – Hàm (`def`), `*args`/`**kwargs`, `return` nhiều giá trị & bẫy tham chiếu (Mutable vs Immutable)**
  - *Lưu ý C++ → Python:* Tránh lỗi *mutable default argument* (`def f(a=[]):`), hiểu `copy` vs `deepcopy`.
  - *Code ra:* Tách lại app To-do list ngày 3 thành các hàm sạch sẽ, rõ ràng.
- [x] **Ngày 6 – Xử lý chuỗi (`str`), `regex` cơ bản & List/Dict Comprehension**
  - *Code ra:* Script làm sạch văn bản thô (bỏ khoảng trắng thừa, bỏ dấu câu, lọc từ rác, chuẩn hóa chữ thường).
- [x] **Ngày 7 – Đọc/ghi file `.txt`, `.json`, `.csv` với `with open(...)` & `pathlib.Path`**
  - *Code ra:* Nâng cấp app To-do list để **lưu thật xuống file `tasks.json`** (tắt mở lại không mất dữ liệu).

### Tuần 2: Tổ chức code & Kết nối thế giới bên ngoài
- [x] **Ngày 8 – `try / except / finally` & Module/Import (chia nhiều file, `if __name__ == "__main__":`)**
  - *Code ra:* Tách To-do list thành nhiều file (`storage.py`, `main.py`) và bắt hết lỗi nhập sai / file lỗi không bị crash.
- [x] **Ngày 9–10 – OOP gọn nhẹ (`Class`, `__init__`, `self`, Dunder methods cơ bản, `dataclass`)**
  - **Sản phẩm thật #1 – Script tự động dọn thư mục:** Quét 1 thư mục (ví dụ `Downloads`), thống kê dung lượng và tự phân loại file (Ảnh, PDF, Video, Code) vào thư mục con.
- [ ] **Ngày 11–12 – Hệ sinh thái hiện đại: `uv` (quản lý môi trường & package), `ruff` (lint/format), `python-dotenv`, gọi API bằng `httpx`**
  - *Code ra:* Script gọi 1 API công khai (thời tiết/tỷ giá), lọc dữ liệu JSON và hiển thị gọn trên terminal.
- [ ] **Ngày 13–14 – Type Hints hiện đại (`list[str]`, `str | None`), `Pydantic` (Structured Output) & gọi LLM API (`google-genai` / `openai`)**
  - **Sản phẩm thật #2 – CLI Tool tóm tắt & trích xuất tài liệu bằng AI:** Đưa vào file `.txt`/`.md` → gọi LLM + `Pydantic` ép trả về JSON chuẩn (tóm tắt, 5 ý chính, action items) và xuất ra file `.md` sạch đẹp.

---

## Giai đoạn 1 (Tuần 3–4): Async, Độ bền hệ thống & Backend AI Service

*Mục tiêu: Tận dụng nền tảng Express.js/DB cũ để dựng Backend AI chịu tải thật, xử lý lỗi chuẩn production.*

- [ ] **Lập trình bất đồng bộ (`asyncio`):** `async def`, `await`, `asyncio.gather` (tương đương `Promise.all` bên JS).
- [ ] **Kiểm soát tải & Chống lỗi API:** `asyncio.Semaphore` (giới hạn concurrency tránh lỗi Rate Limit 429), retry với exponential backoff (`tenacity`), fallback khi 1 provider lỗi.
- [ ] **Generators & Streaming:** Hiểu `yield` / `async yield` để làm tính năng trả chữ theo thời gian thực.
- [ ] **FastAPI:** Routing, Request/Response Models (Pydantic), Dependency Injection, `StreamingResponse` (SSE), Decorators (`@app.get`, đo thời gian chạy).
- [ ] **Database & ORM:** `SQLite` + `SQLAlchemy` (sau đó mở rộng sang `PostgreSQL` hoặc `MongoDB/Motor`) để lưu lịch sử hội thoại và metadata.
- [ ] **Observability cơ bản:** Ghi nhật ký có cấu trúc bằng `logging` hoặc `loguru` (đo latency và số token tiêu thụ của từng request thay vì `print`).
- [ ] **Sản phẩm thật #3 – Personal AI Backend Service:**
  - API chat có streaming như ChatGPT + lưu lịch sử hội thoại vào DB.
  - Endpoint xử lý tóm tắt hàng loạt (10–20 file song song có giới hạn `Semaphore` + tự retry).
  - Tự ghi log thời gian phản hồi và ước tính chi phí token cho mỗi request.

---

## Giai đoạn 2 (Tuần 5–7): Dữ liệu thật, Tìm kiếm & Tự động đánh giá (RAG + Eval)

*Mục tiêu: Làm chủ bài toán cốt lõi của doanh nghiệp — xử lý dữ liệu bẩn, tìm đúng ngữ cảnh, phân quyền và chứng minh chất lượng bằng số liệu.*

- [ ] **Xử lý tài liệu & Dữ liệu:** `PyMuPDF` (`fitz`) / `pdfplumber` (trích xuất văn bản, bảng biểu, giữ số trang), `tiktoken` (đếm token), `NumPy` cơ bản (vector, cosine similarity), `Pandas` cơ bản (đọc/lọc dataset CSV/JSONL).
- [ ] **Chunking & Embeddings:** Chiến lược cắt đoạn thông minh, tạo vector embedding, hiểu giới hạn của tìm kiếm thuần vector.
- [ ] **Hybrid Search & Vector DB:** Lưu và truy vấn với `Qdrant` (local/Docker) hoặc `PostgreSQL + pgvector` (tận dụng nền SQL); kết hợp tìm kiếm từ khóa + vector + reranking.
- [ ] **Phân quyền & Lọc ngữ cảnh (Metadata Filtering / RBAC):** Đảm bảo người dùng chỉ truy xuất được tài liệu thuộc quyền của họ.
- [ ] **Testing & LLM Evaluation (Trụ cột khó bị thay thế):**
  - `pytest` kiểm thử các hàm xử lý dữ liệu/API.
  - Xây bộ dữ liệu test chuẩn (*Golden Dataset* 20–50 câu hỏi + đáp án kỳ vọng).
  - Viết pipeline chấm điểm tự động (đo độ chính xác truy xuất + LLM-as-a-judge) mỗi khi sửa prompt, thuật toán chunking hoặc đổi model.
- [ ] **Sản phẩm thật #4 – Trợ lý Hỏi-Đáp Kho Kiến Thức Cá Nhân (Second Brain RAG + Eval):**
  - Nạp toàn bộ sách PDF, tài liệu, ghi chú cá nhân vào hệ thống.
  - Trả lời câu hỏi kèm **trích dẫn chính xác tên file và số trang**.
  - Có 1 lệnh chạy eval tự động báo điểm chất lượng trước và sau khi bạn tối ưu hệ thống.

---

## Giai đoạn 3 (Tuần 8–10): Agent thực chiến, Tối ưu chi phí & Đóng gói

*Mục tiêu: Xây dựng AI có thể hành động an toàn trong hệ thống thật, kiểm soát tốt chi phí/tốc độ và đóng gói chạy được mọi nơi.*

- [ ] **Tool Calling & Agent Loop từ gốc:** Tự viết vòng lặp Agent bằng Python thuần (LLM quyết định gọi tool → code thực thi → trả kết quả cho LLM) để hiểu bản chất, sau đó mới dùng `LangGraph` cho luồng phức tạp.
- [ ] **An toàn & Kiểm soát (Human-in-the-loop & Guardrails):**
  - Validate input/output, phòng chống Prompt Injection cơ bản.
  - Bắt buộc người dùng xác nhận trước khi Agent thực hiện hành động nhạy cảm (ghi/xóa file, sửa DB, gửi tin).
- [ ] **Tối ưu chi phí & độ trễ:** Caching (tránh gọi lại LLM cho câu hỏi lặp), Model Routing (câu đơn giản dùng model nhỏ/rẻ, câu phức tạp dùng model lớn).
- [ ] **Đóng gói & Triển khai:** Viết `Dockerfile` & `docker-compose.yml` để chạy toàn bộ hệ thống (API + DB/Vector DB) bằng 1 lệnh.
- [ ] **Sản phẩm thật #5 – AI Workflow Agent chạy trên Docker:**
  - Trợ lý có thể tự tra cứu kho kiến thức (GĐ 2), tìm file local, tổng hợp báo cáo/kế hoạch.
  - Có bước hỏi xác nhận trước khi ghi file/thay đổi dữ liệu.
  - Có log theo dõi latency, cache hit và chi phí API rõ ràng.

---

## Hướng mở rộng dài hạn (Sau khi vững 4 giai đoạn trên)

Khi đã thành thạo xây dựng ứng dụng AI ở mức production, bạn có thể phát huy thế mạnh **C/C++** để tiến lên các mảng có hàng rào kỹ thuật cực cao và ít cạnh tranh:
- **AI Infrastructure & Inference Optimization:** Tự triển khai model open-weight trên GPU (`vLLM`, quantization, batching, tối ưu throughput/bộ nhớ) cho doanh nghiệp yêu cầu bảo mật nội bộ (on-premise).
- **Observability chuyên sâu:** Tracing phân tán (`OpenTelemetry`, `Langfuse`), giám sát drift chất lượng trên production.
- **Deep Learning thực dụng (nếu cần):** `PyTorch` & `Hugging Face Transformers` để fine-tune các model nhỏ chuyên biệt (giảm mạnh chi phí và độ trễ so với gọi model lớn).
