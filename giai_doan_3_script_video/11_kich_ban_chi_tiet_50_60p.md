# 11 - Kịch bản chi tiết video 50-60 phút

Bản này là **kịch bản chốt để dựng video** cho chủ đề `Causality for Large Language Models`.

Tôi viết/bố cục bản này sau khi đọc kỹ toàn bộ thư mục `giai_doan_3_script_video`, đặc biệt:

- `04_outline_video_60p.md`: mạch nội dung 8 phần.
- `05_script_video_60p.md`: script theo timecode, có voice-over/text/visual.
- `06_storyboard_video_60p.md`: storyboard 53 cảnh.
- `07_asset_visual_plan.md`: danh sách asset cần dùng/tạo.
- `08_prompt_hinh_anh_animation_theo_asset.md`: prompt hình ảnh/animation theo cảnh.
- `09_ke_hoach_voice_over.md`: bản voice-over dài để tham khảo khi cần mở rộng.
- `10_prompt_notebooklm_video_overview.md`: các yêu cầu tránh nói quá claim.

## Mục tiêu bản chốt

- Thời lượng: `50-60 phút`.
- Đối tượng: sinh viên CNTT năm 3.
- Phong cách: giảng dễ hiểu, ví dụ trước thuật ngữ sau, không đọc slide.
- Cấu trúc: bám sát 8 phần và 53 cảnh trong storyboard.
- Dựng video: mỗi đoạn có `Voice-over`, `Text trên màn hình`, `Visual`, `Nguồn`.

## Ước lượng thời lượng

Toàn bộ file khoảng `7.400-7.500 từ`.

| Tốc độ đọc | Thời lượng ước tính |
|---:|---:|
| 135 từ/phút | khoảng 55 phút |
| 145 từ/phút | khoảng 51 phút |
| 155 từ/phút | khoảng 48 phút |

Khuyến nghị: đọc khoảng `135-145 từ/phút`, dừng nhẹ ở các phần có công thức như `P(Y | do(X=x))`, `SCM`, `counterfactual`, `mediation`, `activation patching`.

## Nguyên tắc nội dung bắt buộc

- Không nói LLM hoàn toàn không hiểu nhân quả; dùng cách nói thận trọng: `có thể nhầm pattern với mechanism`, `cần kiểm chứng`, `chưa ổn định`.
- Không nói `activation patching` chứng minh tuyệt đối cơ chế thật.
- Không nói `Sparse Autoencoder` tự động tìm ra biến nhân quả.
- Không nói mọi câu hỏi `why` đều cần causal inference.
- Không nói OOD chỉ là dữ liệu khó hơn; OOD là môi trường/phân phối thay đổi.
- Không biến robustness thành chỉ chống typo/paraphrase; trọng tâm là causal signal và shortcut.

---

## Thông tin chung

Chủ đề: `Causality for Large Language Models`

Mục tiêu: giảng lại tutorial bằng tiếng Việt trong khoảng 50-60 phút, dễ hiểu cho sinh viên CNTT năm 3, có chiều sâu học thuật nhưng không biến thành bản đọc slide.

Đối tượng: sinh viên CNTT năm 3 đã biết cơ bản về machine learning/deep learning, nhưng chưa chắc đã học causal inference.

Phong cách voice-over:

- Giọng giảng tự nhiên.
- Có ví dụ trước, thuật ngữ sau.
- Không đọc như slide.
- Khi có công thức, giải thích trực giác trước.
- Mỗi đoạn nên có visual đi kèm.

Ước lượng:

- Tổng thời lượng mục tiêu: 50-60 phút.
- Tốc độ đọc khuyến nghị: 135-145 từ/phút.
- Script này đã được giữ ở mức khoảng 7.700 từ để phù hợp mốc 50-60 phút khi đọc tự nhiên.

Nguồn chính:

- `giai_doan_2_hieu_bai_bao/03_phan_tich_tung_chuong.md`
- `Part1.pdf`
- `2024_CausalLLM_Tutorial.pdf`
- `part2/Part2.tex`
- `part3/Part3.tex`
- Transcript YouTube trong `giai_doan_1_trich_xuat_noi_dung/`

---

## 0:00 - 4:00 | Mở đầu: Vì sao LLM cần nhân quả?

### 0:00 - 0:35

**Voice-over**

Hãy tưởng tượng bạn hỏi một hệ thống AI: "Làm sao để phô mai dính hơn trên pizza?". Và nó trả lời rất tự tin rằng bạn có thể dùng một chút keo không độc hại.

Nghe thì buồn cười, nhưng đây không chỉ là một lỗi fact-check. Nó cho thấy một vấn đề sâu hơn: mô hình có thể bắt chước pattern trong văn bản rất tốt, nhưng chưa chắc hiểu cơ chế thật phía sau thế giới.

**Text trên màn hình**

`Trả lời đúng chưa chắc là hiểu đúng`

**Visual**

Màn hình chatbot trả lời tự tin, sau đó zoom vào phần "lý do" sai. Có biểu tượng cảnh báo nhỏ.

**Nguồn**

- Transcript chương 02.
- `Part1.pdf`.

### 0:35 - 1:20

**Voice-over**

Các mô hình ngôn ngữ lớn, như GPT, Gemini hay LLaMA, học từ một lượng văn bản khổng lồ. Chúng rất giỏi dự đoán token tiếp theo, rất giỏi bắt mẫu câu, và trong nhiều trường hợp, rất giỏi trả lời câu hỏi.

Nhưng có một câu hỏi quan trọng hơn: khi mô hình nói "A gây ra B", nó có thật sự hiểu quan hệ nguyên nhân - kết quả không? Hay nó chỉ thấy A và B thường xuất hiện cùng nhau trong dữ liệu?

**Text trên màn hình**

`Pattern ≠ Mechanism`

**Visual**

Hai cột:

- Pattern: hai biểu đồ cùng tăng.
- Mechanism: một sơ đồ nguyên nhân có mũi tên rõ.

**Nguồn**

- `Part1.pdf`.

### 1:20 - 2:10

**Voice-over**

Đó là lý do tutorial này đặt Causal Inference, tức suy luận nhân quả, vào trung tâm của câu chuyện về LLM.

Causal Inference không chỉ hỏi: "Ta quan sát thấy gì?". Nó còn hỏi: "Nếu ta can thiệp thì chuyện gì xảy ra?". Và sâu hơn nữa: "Nếu trong quá khứ ta làm khác đi, kết quả có khác không?".

Ba câu hỏi này sẽ dẫn chúng ta đến ba tầng rất quan trọng: quan sát, can thiệp, và phản thực tế.

**Text trên màn hình**

`Observation → Intervention → Counterfactual`

**Visual**

Sơ đồ ba tầng giống chiếc thang:

1. Association.
2. Intervention.
3. Counterfactual.

**Nguồn**

- `Part1.pdf`.

### 2:10 - 3:10

**Voice-over**

Trong video này, chúng ta sẽ đi theo một mạch rất cụ thể.

Đầu tiên, ta nhìn lại LLM mạnh ở đâu và yếu ở đâu. Sau đó, ta học nền tảng nhân quả: DAG, intervention, counterfactual. Tiếp theo, ta hỏi: LLM có suy luận nhân quả được không? Rồi ta chuyển sang câu hỏi thứ hai: có thể dùng nhân quả để hiểu bên trong LLM không?

Cuối cùng, ta nói về robustness: vì sao một mô hình có thể đúng trong lab, đúng trên benchmark, nhưng lại sai khi triển khai ngoài đời.

**Text trên màn hình**

`LLM → Causality → Reasoning → Interpretability → Robustness`

**Visual**

Timeline 5 phần, mỗi phần có icon:

- LLM.
- Causal graph.
- Brain/question mark.
- Magnifying glass.
- Shield.

**Nguồn**

- `2024_CausalLLM_Tutorial.pdf`.
- `giai_doan_2_hieu_bai_bao/03_phan_tich_tung_chuong.md`.

### 3:10 - 4:00

**Voice-over**

Mục tiêu không phải là biến bạn thành chuyên gia causal inference sau một giờ. Mục tiêu là để bạn có một bản đồ rõ ràng: khi nào LLM chỉ đang học tương quan, khi nào ta cần nói về nguyên nhân, và vì sao các công cụ nhân quả lại quan trọng cho thế hệ AI tiếp theo.

Hãy bắt đầu từ thứ quen thuộc nhất: LLM thực sự đang làm gì?

**Text trên màn hình**

`Câu hỏi chính: LLM hiểu cơ chế hay chỉ học tương quan?`

**Visual**

Zoom từ bản đồ tổng thể vào phần đầu tiên: `LLM`.

**Nguồn**

- `Part1.pdf`.

---

## 4:00 - 11:00 | LLM mạnh ở đâu và yếu ở đâu?

### 4:00 - 5:10

**Voice-over**

Về cốt lõi, một Large Language Model là một mạng neural được huấn luyện để dự đoán token tiếp theo.

Nếu ta có một chuỗi token: "Mưa lớn có thể gây ra...", mô hình sẽ tính xác suất cho các token tiếp theo như "lũ", "ngập", "sạt lở", hoặc nhiều khả năng khác.

Nói ngắn gọn, LLM học phân phối xác suất của ngôn ngữ. Nó học từ rất nhiều ví dụ: câu hỏi, câu trả lời, bài báo, code, hội thoại, tài liệu kỹ thuật.

**Text trên màn hình**

`LLM = mô hình dự đoán token tiếp theo`

**Visual**

Pipeline:

`Text input → Tokenizer → Transformer layers → Language head → Next token`

**Nguồn**

- `Part1.pdf`.

### 5:10 - 6:15

**Voice-over**

Sức mạnh của LLM đến từ việc nó học được rất nhiều pattern: pattern ngữ pháp, pattern lập luận, pattern code, pattern hỏi đáp, thậm chí cả pattern trong các bài giải toán.

Nhưng pattern không giống cơ chế. Một người có thể học thuộc rất nhiều dạng bài mà vẫn không hiểu bản chất. Khi đề đổi một chút, người đó dễ sai.

LLM cũng có thể gặp vấn đề tương tự: nó làm rất tốt trên những gì giống dữ liệu đã học, nhưng khi câu hỏi đòi hỏi hiểu cơ chế, can thiệp, hoặc phản thực tế, kết quả có thể không ổn định.

**Text trên màn hình**

`Giỏi pattern ≠ hiểu bản chất`

**Visual**

Hai học sinh:

- Một người học thuộc dạng đề.
- Một người hiểu nguyên lý.

Sau đó chuyển sang LLM với benchmark quen thuộc và tình huống mới.

**Nguồn**

- `Part1.pdf`.

### 6:15 - 7:30

**Voice-over**

Tutorial chỉ ra ba điểm nghẽn kỹ thuật lớn của LLM.

Thứ nhất là causal reasoning: mô hình có hiểu vì sao một sự kiện dẫn đến sự kiện khác không?

Thứ hai là interpretability: nếu mô hình trả lời đúng hoặc sai, ta có biết lý do bên trong không?

Thứ ba là robustness: nếu input đổi cách diễn đạt, đổi domain, đổi môi trường, mô hình có còn giữ được hiệu năng không?

Ba vấn đề này khác nhau, nhưng cùng có một điểm chung: nếu chỉ nhìn tương quan bề mặt thì không đủ.

**Text trên màn hình**

`3 điểm nghẽn: Reasoning | Interpretability | Robustness`

**Visual**

Ba khối lớn:

- Causal reasoning.
- Interpretability.
- Robustness.

Mỗi khối nối với một icon cảnh báo.

**Nguồn**

- `Part1.pdf`.
- `2024_CausalLLM_Tutorial.pdf`.

### 7:30 - 8:45

**Voice-over**

Lấy ví dụ causal reasoning.

Nếu ta nói: "Khi số người mua kem tăng, số vụ đuối nước cũng tăng", một mô hình chỉ học tương quan có thể nghĩ rằng mua kem làm tăng đuối nước.

Nhưng con người sẽ đặt câu hỏi khác: có biến nào đứng sau cả hai không? Có thể là trời nóng. Trời nóng làm người ta mua kem nhiều hơn, và cũng làm nhiều người đi bơi hơn, nên số vụ đuối nước tăng.

Ở đây, "trời nóng" là nguyên nhân chung.

**Text trên màn hình**

`Common cause: nguyên nhân chung`

**Visual**

DAG:

`Trời nóng → Mua kem`

`Trời nóng → Đi bơi → Đuối nước`

Không có mũi tên trực tiếp từ mua kem sang đuối nước.

**Nguồn**

- Transcript chương 04.
- `Part1.pdf`.

### 8:45 - 9:45

**Voice-over**

Với interpretability, câu hỏi là: nếu mô hình trả lời sai, ta có biết nó sai vì đâu không?

Ví dụ, một LLM có thể đánh giá hồ sơ ứng viên khác nhau chỉ vì tên riêng hoặc giới tính trong prompt thay đổi. Nếu vậy, ta không chỉ muốn biết output sai. Ta muốn biết yếu tố nào gây ra sự thay đổi đó.

Đây là lúc causal thinking trở nên hữu ích: ta thay đổi một yếu tố, giữ các yếu tố khác cố định, rồi đo tác động lên output.

**Text trên màn hình**

`Thay đổi một yếu tố → đo tác động lên output`

**Visual**

Hai prompt giống nhau, chỉ đổi tên `John` thành `Mary`; output score thay đổi.

**Nguồn**

- `part2/Part2.tex`.

### 9:45 - 10:40

**Voice-over**

Với robustness, vấn đề còn thực tế hơn.

Một mô hình có thể đạt điểm rất cao trong benchmark vì nó học shortcut: từ khóa, format, template, hoặc một artifact trong dữ liệu. Nhưng khi môi trường đổi, shortcut đó không còn đúng.

Nói cách khác, mô hình đúng trong lab, nhưng sai khi triển khai.

**Text trên màn hình**

`Đúng trong lab ≠ đáng tin ngoài đời`

**Visual**

Biểu đồ ID performance cao, OOD performance tụt. Gợi ý dùng `part3/figs/invariance_bar.png`.

**Nguồn**

- `part3/Part3.tex`.

### 10:40 - 11:00

**Voice-over**

Để hiểu ba vấn đề này, ta cần một bộ công cụ nền tảng. Và bộ công cụ đó bắt đầu từ câu hỏi rất đơn giản: tương quan khác nhân quả như thế nào?

**Text trên màn hình**

`Bắt đầu từ: Correlation vs Causation`

**Visual**

Chuyển cảnh sang DAG đầu tiên.

---

## 11:00 - 24:00 | Nền tảng Causal Inference

### 11:00 - 12:15

**Voice-over**

Correlation, hay tương quan, nghĩa là hai hiện tượng thường xuất hiện cùng nhau.

Causation, hay nhân quả, nghĩa là một hiện tượng tạo ra, ảnh hưởng, hoặc thay đổi hiện tượng kia theo một cơ chế nào đó.

Ví dụ: gà gáy thường xảy ra trước khi mặt trời mọc. Nhưng gà gáy không làm mặt trời mọc. Hai sự kiện có thứ tự thời gian, thậm chí có thể xuất hiện cùng nhau rất thường xuyên, nhưng không có nghĩa là có quan hệ nhân quả.

**Text trên màn hình**

`Cùng xảy ra ≠ gây ra`

**Visual**

Gà gáy → mặt trời mọc, sau đó dấu X trên mũi tên nhân quả.

**Nguồn**

- `Part1.pdf`.

### 12:15 - 13:25

**Voice-over**

Trong causal inference, ta thường biểu diễn giả thuyết nhân quả bằng một đồ thị có hướng, gọi là DAG: Directed Acyclic Graph.

Mỗi node là một biến. Mỗi mũi tên là một quan hệ nhân quả trực tiếp.

Ví dụ:

Mưa làm đường ướt.

Máy phun nước cũng làm đường ướt.

Đường ướt có thể làm nguy cơ tai nạn tăng.

Khi vẽ ra graph, ta không chỉ ghi lại dữ liệu. Ta ghi lại giả thuyết về cơ chế sinh ra dữ liệu.

**Text trên màn hình**

`DAG = biến + mũi tên nhân quả`

**Visual**

DAG:

`Mưa → Đường ướt → Tai nạn`

`Máy phun nước → Đường ướt`

**Nguồn**

- `Part1.pdf`.

### 13:25 - 14:40

**Voice-over**

Tại sao graph lại quan trọng?

Bởi vì nếu không có graph, ta dễ nhầm giữa nguyên nhân thật và nguyên nhân giả.

Quay lại ví dụ kem và đuối nước. Nếu chỉ nhìn dữ liệu, ta thấy lượng kem bán ra và số vụ đuối nước cùng tăng. Nhưng graph đúng hơn sẽ là:

Trời nóng làm lượng kem bán ra tăng.

Trời nóng cũng làm nhiều người đi bơi hơn.

Đi bơi nhiều hơn làm nguy cơ đuối nước tăng.

Vậy trời nóng là confounder, tức biến gây nhiễu hoặc nguyên nhân chung.

**Text trên màn hình**

`Confounder = nguyên nhân chung gây nhiễu`

**Visual**

DAG common cause, highlight node `Trời nóng`.

**Nguồn**

- `Part1.pdf`.

### 14:40 - 15:55

**Voice-over**

Điểm tiếp theo là Structural Causal Model, viết tắt là SCM.

Nếu DAG cho ta hình dạng của quan hệ nhân quả, thì SCM nói rõ hơn: mỗi biến được sinh ra bởi một hàm, một cơ chế.

Ví dụ:

Đường ướt bằng một hàm của mưa và máy phun nước.

Tai nạn bằng một hàm của đường ướt, mật độ xe, và nhiều yếu tố khác.

Ý tưởng quan trọng là: dữ liệu không tự nhiên xuất hiện. Nó được sinh ra bởi các cơ chế. Nếu ta hiểu cơ chế, ta có thể dự đoán điều gì xảy ra khi can thiệp.

**Text trên màn hình**

`SCM = graph + cơ chế sinh biến`

**Visual**

Node trong DAG biến thành các phương trình đơn giản:

`WetRoad = f(Rain, Sprinkler)`

`Accident = g(WetRoad, Traffic)`

**Nguồn**

- `Part1.pdf`.

### 15:55 - 17:20

**Voice-over**

Bây giờ ta đến khái niệm quan trọng nhất: intervention, hay can thiệp.

Quan sát và can thiệp là hai việc khác nhau.

Quan sát là: tôi nhìn những người có X bằng x và xem Y như thế nào. Ký hiệu là `P(Y | X = x)`.

Can thiệp là: tôi ép X nhận giá trị x, bằng một hành động từ bên ngoài, rồi xem Y thay đổi ra sao. Ký hiệu là `P(Y | do(X = x))`.

Sự khác biệt nhỏ trong ký hiệu này là một khác biệt rất lớn trong ý nghĩa.

**Text trên màn hình**

`P(Y | X=x) ≠ P(Y | do(X=x))`

**Visual**

Hai khung:

- Observation: chọn nhóm có X=x.
- Intervention: cắt mũi tên vào X, ép X=x.

**Nguồn**

- `Part1.pdf`.

### 17:20 - 18:30

**Voice-over**

Ví dụ: nếu ta quan sát những người uống thuốc và thấy họ khỏi bệnh nhiều hơn, ta chưa chắc biết thuốc có tác dụng thật.

Có thể những người uống thuốc bệnh nhẹ hơn. Có thể họ được chăm sóc tốt hơn. Có thể họ có điều kiện kinh tế tốt hơn.

Câu hỏi nhân quả đúng là: nếu cùng một nhóm người đó không uống thuốc, kết quả có khác không?

Đây là lý do causal inference quan tâm đến can thiệp và phản thực tế, không chỉ quan sát.

**Text trên màn hình**

`Câu hỏi đúng: Nếu không can thiệp thì sao?`

**Visual**

Hai nhánh:

- Thế giới thật: uống thuốc → khỏi.
- Thế giới phản thực tế: không uống thuốc → ?

**Nguồn**

- `Part1.pdf`.

### 18:30 - 19:45

**Voice-over**

Khái niệm phản thực tế, counterfactual, là tầng sâu nhất.

Counterfactual hỏi: trong chính tình huống đã xảy ra đó, nếu ta làm khác đi, kết quả sẽ thế nào?

Ví dụ: bệnh nhân này đã uống thuốc và đã khỏi. Câu hỏi phản thực tế là: nếu chính bệnh nhân này không uống thuốc, liệu họ có khỏi không?

Ta không thể quan sát trực tiếp cả hai thế giới. Vì vậy counterfactual luôn cần một mô hình nhân quả phía sau.

**Text trên màn hình**

`Counterfactual: Nếu lúc đó làm khác đi thì sao?`

**Visual**

Một timeline tách thành hai nhánh: actual world và counterfactual world.

**Nguồn**

- `Part1.pdf`.

### 19:45 - 21:00

**Voice-over**

Judea Pearl thường mô tả ba tầng này như một chiếc thang nhân quả.

Tầng một là association: ta thấy gì trong dữ liệu?

Tầng hai là intervention: nếu ta làm gì đó, chuyện gì xảy ra?

Tầng ba là counterfactual: nếu ta đã làm khác đi, kết quả sẽ thế nào?

LLM hiện nay rất mạnh ở tầng association. Nhưng tutorial này đặt câu hỏi: LLM có thể leo lên tầng intervention và counterfactual một cách đáng tin cậy không?

**Text trên màn hình**

`Association → Intervention → Counterfactual`

**Visual**

Pearl ladder, highlight từng tầng.

**Nguồn**

- `Part1.pdf`.

### 21:00 - 22:20

**Voice-over**

Khi đưa các khái niệm này vào LLM, tutorial thường tổ chức thành ba hướng lớn.

Hướng thứ nhất là `Causality IN LLMs`: trong chính LLM có năng lực suy luận nhân quả hay không? Ví dụ, nó có biết trời nóng là nguyên nhân chung của kem bán chạy và đuối nước tăng không?

Hướng thứ hai là `Causality FOR LLMs`: ta dùng công cụ nhân quả để cải thiện, kiểm thử hoặc giải thích LLM. Ví dụ, nếu output đổi khi ta thay một từ trong prompt, yếu tố đó có đang gây ảnh hưởng lên hành vi mô hình không?

Hướng thứ ba là `Causality WITH LLMs`: ta dùng LLM để hỗ trợ nghiên cứu nhân quả, chẳng hạn đọc tài liệu, gợi ý biến, sinh giả thuyết, hoặc hỗ trợ người dùng đặt câu hỏi nhân quả.

Trong video này, ta tập trung nhiều nhất vào hai hướng đầu tiên, vì chúng liên quan trực tiếp đến việc đánh giá và hiểu LLM.

**Text trên màn hình**

`Causality IN LLMs`  
`Causality FOR LLMs`  
`Causality WITH LLMs`

**Visual**

Ba nhánh từ `Causality x LLMs`:

- LLM suy luận nhân quả.
- Nhân quả giúp hiểu/cải thiện LLM.
- LLM hỗ trợ nghiên cứu nhân quả.

**Nguồn**

- `Part1.pdf`.
- `2024_CausalLLM_Tutorial.pdf`.

### 22:20 - 24:00

**Voice-over**

Chốt lại phần nền tảng:

Nếu chỉ quan sát dữ liệu, ta thấy tương quan.

Nếu có graph và giả thuyết cơ chế, ta có thể hỏi về nguyên nhân.

Nếu can thiệp vào một biến, ta hỏi điều gì sẽ xảy ra.

Nếu hỏi về một thế giới đã không xảy ra, ta đang hỏi counterfactual.

Bây giờ, ta quay lại với LLM: một mô hình học từ văn bản có thể xử lý các câu hỏi này tốt đến đâu?

Đây là câu hỏi rất quan trọng. Bởi vì nếu LLM chỉ mạnh ở tầng association, nó có thể trả lời rất mượt nhưng vẫn nhầm bản chất. Còn nếu LLM thật sự xử lý được intervention và counterfactual một cách ổn định, nó sẽ hữu ích hơn nhiều trong khoa học, y tế, chính sách, tài chính và các hệ thống ra quyết định.

**Text trên màn hình**

`Từ dữ liệu → graph → intervention → counterfactual`

**Visual**

Tổng hợp bốn khái niệm bằng một flowchart.

---

## 24:00 - 36:00 | LLM có suy luận nhân quả được không?

### 24:00 - 25:15

**Voice-over**

Khi hỏi "LLM có suy luận nhân quả được không?", ta cần cẩn thận. Vì có nhiều mức độ khác nhau.

Một câu hỏi dễ là: "Mưa có làm đường ướt không?". Với kiến thức phổ thông, LLM thường trả lời được.

Nhưng một câu hỏi khó hơn là: "Nếu ta can thiệp để tắt máy phun nước, xác suất đường ướt có giảm không, trong khi trời vẫn mưa?". Câu này yêu cầu mô hình hiểu graph và loại câu hỏi can thiệp.

Khó hơn nữa là counterfactual: "Nếu hôm qua không mưa, con đường đó có còn ướt không?"

**Text trên màn hình**

`Causal question có nhiều mức khó`

**Visual**

Ba câu hỏi xếp theo độ khó: factual, interventional, counterfactual.

**Nguồn**

- Transcript chương 06.

### 25:15 - 26:40

**Voice-over**

Trong tutorial, một ví dụ quan trọng là việc LLM suy luận từ tương quan sang nhân quả.

Nếu trong văn bản có câu: "Khi lượng kem bán ra tăng, số vụ cá mập tấn công cũng tăng", LLM không nên kết luận ngay rằng kem làm tăng cá mập tấn công.

Nó cần nghĩ đến biến ẩn: thời tiết nóng làm người ta mua kem nhiều hơn và cũng làm nhiều người đi biển hơn.

Đây là bài toán rất tự nhiên với con người, nhưng với mô hình học từ text, không phải lúc nào cũng ổn định.

Các benchmark kiểu Corr2Cause đi theo tinh thần này: đưa cho mô hình các mô tả bằng ngôn ngữ, hoặc các quan hệ thống kê, rồi kiểm tra xem nó có suy ra đúng hướng nhân quả, common cause, hoặc quan hệ không nhân quả hay không.

Điểm khó là mô hình có thể từng thấy rất nhiều câu về "correlation is not causation", nhưng khi vào một tình huống cụ thể, nó vẫn có thể trả lời theo pattern quen thuộc thay vì dựng graph đúng.

**Text trên màn hình**

`Ẩn sau tương quan có thể là common cause`

**Visual**

Biểu đồ tương quan bị "mở ra" thành DAG có common cause.

**Nguồn**

- Transcript chương 04.

### 26:40 - 28:00

**Voice-over**

Có hai hướng lớn để xử lý causal reasoning với LLM.

Hướng thứ nhất là dùng LLM như một trợ lý ngôn ngữ, nhưng giao phần tính toán nhân quả cho công cụ ngoài.

Ví dụ, LLM đọc câu hỏi tự nhiên, trích xuất các biến, đề xuất graph, xác định query là intervention hay counterfactual, rồi gọi một causal engine để tính.

Cách này giống như cho sinh viên dùng máy tính và bảng công thức. Nó có thể đáng tin hơn khi bài toán formal rõ.

**Text trên màn hình**

`LLM + causal tool`

**Visual**

Pipeline:

`Question → LLM parser → DAG/query → Causal engine → Explanation`

**Nguồn**

- Transcript chương 05.
- `2024_CausalLLM_Tutorial.pdf`.

### 28:00 - 29:20

**Voice-over**

Hướng thứ hai là làm cho LLM tự học kỹ năng nhân quả bên trong.

Ta có thể thêm dữ liệu huấn luyện, thêm các bài toán nhân quả, hoặc thêm ràng buộc để mô hình học tốt hơn các quan hệ như cause-effect, intervention, counterfactual.

Cách này tiện hơn khi câu hỏi tự nhiên, mở, khó formalize. Nhưng nó cũng khó kiểm soát hơn, vì ta không luôn biết mô hình đã suy luận đúng hay chỉ học thêm pattern mới.

**Text trên màn hình**

`Internal causal reasoning`

**Visual**

Hai cột:

- Tool-augmented.
- Internal reasoning.

So sánh ưu/nhược ngắn.

**Nguồn**

- Transcript chương 05.

### 29:20 - 30:50

**Voice-over**

Để đánh giá LLM, các benchmark như CLadder đặt câu hỏi formal hơn.

Một bài toán causal reasoning không chỉ yêu cầu trả lời yes hoặc no. Nó yêu cầu mô hình đọc mô tả, xác định biến, hiểu graph, phân biệt observation với intervention, rồi mới trả lời.

Điểm khó nằm ở query formalization: chuyển câu hỏi tự nhiên thành một câu hỏi nhân quả đúng.

Nếu formalize sai, câu trả lời sau đó có thể sai dù phần tính toán đúng.

Hãy để ý: đây là khác biệt giữa "biết nói về nhân quả" và "làm suy luận nhân quả".

Một mô hình có thể giải thích rất hay rằng "ta cần kiểm soát confounder", nhưng khi đưa vào một graph cụ thể, nó lại chọn sai biến cần điều chỉnh. Vì vậy benchmark formal không chỉ kiểm tra kiến thức định nghĩa, mà kiểm tra khả năng vận dụng định nghĩa vào từng bài toán.

**Text trên màn hình**

`Text → Variables → Graph → Query → Answer`

**Visual**

Flowchart 5 bước.

**Nguồn**

- Transcript chương 06.
- `2024_CausalLLM_Tutorial.pdf`.

### 30:50 - 32:15

**Voice-over**

Hãy lấy một ví dụ nhỏ.

Giả sử ta có mô tả: gene G ảnh hưởng đến việc hút thuốc. Hút thuốc ảnh hưởng đến vàng răng. Gene G cũng ảnh hưởng đến nguy cơ bệnh phổi.

Câu hỏi quan sát là: "Những người hút thuốc có nguy cơ bệnh phổi cao hơn không?"

Câu hỏi can thiệp là: "Nếu ta can thiệp để một người không hút thuốc, nguy cơ bệnh phổi có giảm không?"

Hai câu nghe giống nhau, nhưng không hề giống nhau. Một câu là quan sát. Một câu là can thiệp.

Nếu LLM không phân biệt được hai câu này, nó có thể lấy kết quả quan sát để trả lời câu hỏi can thiệp. Đây là lỗi rất nguy hiểm trong các ứng dụng ra quyết định, vì quyết định thực tế luôn là can thiệp: cho thuốc hay không, tăng giá hay không, đổi chính sách hay không.

**Text trên màn hình**

`Observation question ≠ Intervention question`

**Visual**

DAG gene, smoking, yellow teeth, lung disease. Sau đó highlight hai query khác nhau.

**Nguồn**

- `Part1.pdf`.
- Transcript chương 06.

### 32:15 - 33:30

**Voice-over**

Một điểm rất thực tế trong tutorial là: không phải mọi câu hỏi "vì sao" đều cần do-calculus.

Nếu bạn hỏi: "Vì sao laptop của tôi nóng?", có thể chỉ cần kiến thức kỹ thuật thông thường: bụi, quạt, CPU, nhiệt độ phòng.

Nhưng nếu bạn hỏi: "Nếu trường chuyển sang học online, điểm trung bình của sinh viên có giảm không?", đó là câu hỏi về causal effect. Ta cần dữ liệu, giả định và thiết kế phân tích nghiêm túc hơn.

**Text trên màn hình**

`Không phải mọi câu hỏi "why" đều cần causal engine`

**Visual**

Router:

`Question → Knowledge / RAG / Math / Causal inference`

**Nguồn**

- Transcript chương 07.

### 33:30 - 34:45

**Voice-over**

Vì vậy, một chatbot tương lai có thể cần một router.

Khi người dùng hỏi, hệ thống đầu tiên phân loại câu hỏi. Nếu đó là câu hỏi kiến thức, dùng retrieval hoặc trả lời trực tiếp. Nếu là câu hỏi toán, dùng công cụ tính toán. Nếu là câu hỏi nhân quả, phân loại tiếp: observation, intervention hay counterfactual.

Sau đó mới chọn cách giải phù hợp.

Đây là cách đưa causal reasoning vào hệ thống AI thực tế, thay vì kỳ vọng một mô hình duy nhất tự làm mọi thứ.

**Text trên màn hình**

`Router chọn đúng cách giải`

**Visual**

Sơ đồ decision tree cho chatbot.

**Nguồn**

- Transcript chương 07.

### 34:45 - 36:00

**Voice-over**

Chốt lại phần này: LLM có thể biểu hiện khả năng suy luận nhân quả, nhưng ta không nên chỉ nhìn câu trả lời cuối cùng.

Ta cần kiểm tra quá trình: mô hình có xác định đúng biến không? Có hiểu graph không? Có phân biệt observation và intervention không? Có biết khi nào cần công cụ ngoài không?

Và sau khi hỏi LLM có hiểu nhân quả trong thế giới không, ta chuyển sang câu hỏi thứ hai: có thể dùng nhân quả để hiểu chính LLM không?

Đây là một chuyển hướng rất thú vị. Ban đầu, đối tượng nhân quả là thế giới: mưa, đường ướt, thuốc, bệnh, chính sách, kết quả. Nhưng từ đây, đối tượng nghiên cứu lại chính là mô hình. Ta sẽ hỏi: thành phần nào của prompt gây ra output? Thành phần nào bên trong Transformer chịu trách nhiệm cho một hành vi?

**Text trên màn hình**

`Không chỉ hỏi: trả lời đúng không?`  
`Mà hỏi: suy luận đúng không?`

**Visual**

Chuyển từ "world causality" sang "model causality": thế giới bên ngoài -> bên trong LLM.

---

## 36:00 - 43:00 | Black-box behavioral tests: hiểu LLM từ hành vi

### 36:00 - 37:10

**Voice-over**

Khi muốn hiểu một LLM, cách đơn giản nhất là coi nó như một hộp đen.

Ta đưa input vào, quan sát output, rồi thiết kế các biến thể của input để xem output thay đổi thế nào.

Nếu viết theo toán học, ta có thể xem LLM như một hàm:

Y bằng f theta của X.

X là prompt, context, hoặc input text. Y là output, score, hoặc xác suất một câu trả lời.

**Text trên màn hình**

`Y = fθ(X)`

**Visual**

Hộp đen LLM: input X đi vào, output Y đi ra.

**Nguồn**

- `part2/Part2.tex`.

### 37:10 - 38:20

**Voice-over**

Behavioral test trở nên có màu sắc nhân quả khi ta thay đổi một yếu tố trong input một cách có kiểm soát.

Ví dụ, cùng một hồ sơ ứng viên, ta chỉ đổi tên từ John sang Mary.

Cùng một bài toán số học, ta chỉ đổi template câu hỏi.

Cùng một nội dung, ta chỉ paraphrase cách diễn đạt.

Nếu output đổi mạnh dù label đúng không đổi, ta có lý do nghi ngờ mô hình đang dựa vào cue bề mặt.

**Text trên màn hình**

`Can thiệp lên input, giữ label bất biến`

**Visual**

Ba ví dụ prompt pairs:

- đổi tên.
- đổi template.
- paraphrase.

**Nguồn**

- `part2/Part2.tex`.

### 38:20 - 39:30

**Voice-over**

Điểm mấu chốt là phải giữ các yếu tố khác bất biến.

Nếu ta đổi quá nhiều thứ cùng lúc, ta không biết output đổi vì yếu tố nào.

Đây cũng giống thí nghiệm khoa học: muốn đo tác động của một biến, ta cố kiểm soát các biến còn lại.

Trong NLP, điều này khó hơn vì ngôn ngữ rất linh hoạt. Một paraphrase có thể vô tình đổi sắc thái, đổi độ khó, hoặc đổi thông tin ẩn.

Vì vậy khi thiết kế test-set nhân quả cho LLM, ta phải rất cẩn thận. Nếu muốn kiểm tra bias theo tên riêng, ta không nên đồng thời đổi cả nghề nghiệp, kinh nghiệm và văn phong. Nếu muốn kiểm tra robustness với paraphrase, ta phải chắc rằng paraphrase thật sự giữ nguyên ý nghĩa và label.

**Text trên màn hình**

`Chỉ thay một biến nếu muốn đo effect của biến đó`

**Visual**

Thí nghiệm có nhiều biến, highlight một biến đang can thiệp.

**Nguồn**

- `part2/Part2.tex`.

### 39:30 - 40:45

**Voice-over**

Trong phần này, ta có thể đo effect bằng nhiều chỉ số.

Nếu là task phân loại, ta đo accuracy.

Nếu là mô hình sinh văn bản, ta có thể đo logit gap giữa hai token.

Nếu là bài toán an toàn, ta có thể đo toxicity score.

Nếu là fairness, ta đo output thay đổi ra sao khi thuộc tính nhạy cảm thay đổi.

Điểm chung là: ta không chỉ hỏi output là gì, mà hỏi output thay đổi bao nhiêu khi ta can thiệp vào input.

**Text trên màn hình**

`Effect = output thay đổi bao nhiêu?`

**Visual**

Biểu đồ bar hoặc line. Gợi ý dùng `part2/figs/behavioral_perturbation.png`.

**Nguồn**

- `part2/Part2.tex`.
- `part2/figs/behavioral_perturbation.png`.

### 40:45 - 41:55

**Voice-over**

Tuy nhiên, black-box test có giới hạn.

Nó cho ta biết hành vi thay đổi, nhưng không nói chắc cơ chế bên trong là gì.

Nếu thay tên riêng làm output đổi, ta biết tên riêng có ảnh hưởng lên hành vi. Nhưng ta chưa biết layer nào, attention head nào, feature nào trong model tạo ra ảnh hưởng đó.

Để trả lời câu hỏi cơ chế, ta phải mở hộp đen.

Nói cách khác: black-box test giống như khám triệu chứng. Ta biết bệnh nhân sốt, ho, mệt. Nhưng để biết cơ chế bệnh lý bên trong, ta cần xét nghiệm sâu hơn. Với LLM cũng vậy: behavioral test phát hiện hiện tượng, còn mechanistic interpretability cố truy tìm cơ chế.

**Text trên màn hình**

`Black-box: biết hành vi, chưa biết cơ chế`

**Visual**

Hộp đen có dấu hỏi bên trong. Sau đó camera zoom vào bên trong hộp.

**Nguồn**

- `part2/Part2.tex`.

### 41:55 - 43:00

**Voice-over**

Chốt lại: black-box behavioral tests là cách rất thực dụng để kiểm tra LLM.

Nó giúp ta phát hiện bias, shortcut, độ nhạy với prompt, và các lỗi hành vi.

Nhưng nếu muốn biết "vì sao" ở mức cơ chế nội bộ, ta cần white-box interpretability. Và đây là lúc causal mediation, activation patching và sparse autoencoder xuất hiện.

**Text trên màn hình**

`Từ hành vi → cơ chế`

**Visual**

Chuyển cảnh từ black-box sang các layer Transformer bên trong.

---

## 43:00 - 51:00 | White-box interpretability: mediation, activation patching, SAE

### 43:00 - 44:10

**Voice-over**

White-box interpretability bắt đầu từ một ý tưởng: thay vì chỉ nhìn input và output, ta nhìn vào trạng thái nội bộ của mô hình.

Trong Transformer, giữa input và output có rất nhiều activation: ở từng layer, từng attention head, từng neuron hoặc feature.

Nếu ta xem những activation này như biến trung gian, ta có thể đặt câu hỏi nhân quả: phần nào trong model chịu trách nhiệm cho hành vi?

**Text trên màn hình**

`Activation = biến trung gian bên trong model`

**Visual**

Transformer layers, highlight một activation ở giữa.

**Nguồn**

- `part2/Part2.tex`.

### 44:10 - 45:25

**Voice-over**

Trong causal mediation, ta có ba thành phần.

Treatment: thứ ta thay đổi ban đầu. Trong LLM, đó có thể là một thay đổi trong prompt.

Mediator: biến trung gian. Trong LLM, đó có thể là activation của một head, neuron, hoặc feature.

Outcome: kết quả cần đo. Ví dụ, xác suất mô hình chọn token này thay vì token kia.

Graph đơn giản là: T đi đến M, M đi đến Y, và T cũng có thể đi thẳng đến Y.

**Text trên màn hình**

`Treatment → Mediator → Outcome`

**Visual**

DAG mediation: `T -> M -> Y` và `T -> Y`.

**Nguồn**

- `part2/Part2.tex`.

### 45:25 - 46:45

**Voice-over**

Ví dụ ngoài đời: tập thể dục có thể làm giảm nguy cơ bệnh tim. Nhưng một phần hiệu ứng đó đi qua huyết áp.

Treatment là tập thể dục.

Mediator là huyết áp.

Outcome là nguy cơ bệnh tim.

Ta hỏi: tác động của tập thể dục lên bệnh tim có bao nhiêu phần đi qua huyết áp?

Trong LLM, ta hỏi tương tự: tác động của prompt lên output có bao nhiêu phần đi qua một activation cụ thể?

**Text trên màn hình**

`Hiệu ứng đi qua mediator là bao nhiêu?`

**Visual**

So sánh y học và LLM:

- Exercise -> Blood pressure -> Heart risk.
- Prompt -> Activation -> Output.

**Nguồn**

- `part2/Part2.tex`.

### 46:45 - 48:05

**Voice-over**

Activation patching là một thao tác thực nghiệm để kiểm tra điều này.

Ta chạy model với prompt A và lưu activation.

Ta chạy model với prompt B, nhưng tại một vị trí nào đó, ta thay activation của B bằng activation lấy từ A.

Sau đó ta xem output có đổi không.

Nếu output đổi mạnh, activation được patch có thể nằm trên đường cơ chế quan trọng.

Trực giác ở đây rất giống counterfactual. Ta đang hỏi: nếu prompt B vẫn là prompt B, nhưng một phần trạng thái bên trong của nó giống prompt A, thì output sẽ thế nào?

Nếu chỉ một thay đổi nhỏ ở activation làm output chuyển từ đáp án sai sang đúng, hoặc từ "he" sang "she", thì activation đó đáng được chú ý.

**Text trên màn hình**

`Activation patching: thay activation để đo vai trò`

**Visual**

Hai luồng prompt A và prompt B chạy song song. Một mũi tên copy activation từ A sang B.

**Nguồn**

- `part2/Part2.tex`.
- Transcript chương 10.

### 48:05 - 49:10

**Voice-over**

Nhưng có một vấn đề khó: chọn mediator nào?

Nếu chọn quá ít, ta bỏ sót cơ chế.

Nếu chọn quá nhiều, ta gần như lấy cả model, và lời giải thích trở nên vô nghĩa.

Đây là lý do causal abstraction và representation learning quan trọng. Ta cần tìm mức biến phù hợp: không quá thấp như từng chiều activation nhiễu, cũng không quá cao đến mức mơ hồ.

Một cách nói khác: giải thích tốt phải nằm đúng tầng. Nếu hỏi vì sao xe dừng lại, ta không muốn câu trả lời ở mức từng phân tử cao su trong bánh xe. Ta muốn nghe về phanh, ma sát, vận tốc và lực. Với LLM, ta cũng cần tìm những biến nội bộ ở mức vừa đủ ý nghĩa.

**Text trên màn hình**

`Chọn biến ở mức nào?`

**Visual**

Thang mức độ:

`Neuron → Head → Feature → Circuit → High-level concept`

**Nguồn**

- `part2/Part2.tex`.

### 49:10 - 50:10

**Voice-over**

Sparse Autoencoder, hay SAE, là một công cụ đang được dùng nhiều trong interpretability.

Ý tưởng là lấy activation gốc, thường rất khó hiểu, rồi học một tập feature thưa hơn. "Thưa" nghĩa là tại một thời điểm chỉ một số ít feature bật lên.

Hy vọng là các feature này dễ diễn giải hơn neuron gốc.

Nhưng cần nói rõ: SAE không tự động tạo ra biến nhân quả đúng. Nó chỉ giúp ta có ứng viên feature tốt hơn để phân tích và can thiệp.

**Text trên màn hình**

`SAE giúp tìm feature, không tự đảm bảo nhân quả`

**Visual**

Activation -> SAE encoder -> sparse features -> decoder. Gợi ý dùng `part2/figs/sae_tradeoff.png`.

**Nguồn**

- `part2/Part2.tex`.
- `part2/figs/sae_tradeoff.png`.

### 50:10 - 51:00

**Voice-over**

Chốt lại phần interpretability:

Black-box test giúp ta đo hành vi.

White-box test giúp ta can thiệp vào bên trong model.

Causal mediation cho ta ngôn ngữ để hỏi: hiệu ứng đi qua biến trung gian nào?

Activation patching cho ta một cách thực nghiệm để kiểm tra câu hỏi đó.

Và SAE có thể giúp ta tìm feature dễ hiểu hơn để làm mediator.

Nhưng hãy giữ một thái độ thận trọng: các công cụ này giúp ta đặt câu hỏi tốt hơn và làm thí nghiệm tốt hơn, chứ không tự động biến một mô hình khổng lồ thành hoàn toàn minh bạch.

**Text trên màn hình**

`Behavior → Mechanism → Intervention inside model`

**Visual**

Mindmap nhỏ của phần interpretability.

---

## 51:00 - 58:00 | Robustness: đúng trong lab nhưng sai khi triển khai

### 51:00 - 52:10

**Voice-over**

Bây giờ ta sang vấn đề thứ ba: robustness.

Một mô hình có thể đạt điểm rất cao trên benchmark, nhưng khi triển khai thật lại sai. Lý do thường là mô hình học shortcut.

Shortcut là tín hiệu bề mặt chỉ đúng trong dữ liệu huấn luyện, nhưng không phải cơ chế thật.

Trong causal language, ta phân biệt causal signal và spurious signal.

**Text trên màn hình**

`Causal signal vs Spurious signal`

**Visual**

Hai loại tín hiệu:

- Causal signal: đi vào label ổn định.
- Spurious signal: cue bề mặt, dễ đổi theo môi trường.

**Nguồn**

- `part3/Part3.tex`.

### 52:10 - 53:30

**Voice-over**

Ví dụ, trong một benchmark, các câu hỏi có đáp án "No" có thể vô tình dài hơn, hoặc có một template đặc biệt.

Mô hình học shortcut: thấy template đó thì đoán "No".

Trong tập test cùng phân phối, nó có thể đạt điểm cao. Nhưng khi người ta random hóa template hoặc đổi domain, shortcut không còn đúng, và performance tụt.

Đó là khác biệt giữa ID, in-distribution, và OOD, out-of-distribution.

ID nghĩa là dữ liệu test giống phân phối huấn luyện. OOD nghĩa là dữ liệu đã đổi môi trường: domain khác, template khác, ngôn ngữ khác, hoặc cách hỏi khác.

Một mô hình robust không chỉ cần cao điểm ở ID. Nó cần giữ được logic đúng khi OOD, ít nhất trong những thay đổi không làm đổi bản chất bài toán.

**Text trên màn hình**

`ID cao, OOD thấp`

**Visual**

Biểu đồ ID/OOD. Gợi ý dùng `part3/figs/invariance_bar.png`.

**Nguồn**

- `part3/Part3.tex`.

### 53:30 - 54:40

**Voice-over**

Từ góc nhìn nhân quả, ta muốn mô hình dựa vào causal signal, tức thông tin thật sự quyết định label.

Còn spurious signal là những cue tình cờ liên quan đến label trong một môi trường.

Khi môi trường đổi, quan hệ giữa spurious signal và label có thể đổi, thậm chí đảo chiều.

Vì vậy mô hình dựa vào shortcut sẽ không robust.

**Text trên màn hình**

`Cơ chế thật ổn định hơn shortcut`

**Visual**

Dùng `part3/figs/spurious_scatter.png`: shortcut đổi khi môi trường đổi.

**Nguồn**

- `part3/Part3.tex`.

### 54:40 - 55:50

**Voice-over**

Causal invariance là ý tưởng rằng cơ chế thật thường ổn định qua môi trường.

Ví dụ, trong nhiều domain khác nhau, nếu thông tin y khoa cốt lõi giống nhau, chẩn đoán hợp lý phải giống nhau, dù câu chữ, format, hoặc bệnh viện khác nhau.

Nếu một mô hình đổi output chỉ vì prompt được paraphrase, hoặc vì tên riêng thay đổi trong khi nội dung nhân quả không đổi, đó là dấu hiệu kém robust.

**Text trên màn hình**

`Invariant mechanism across environments`

**Visual**

Nhiều environment khác nhau cùng trỏ về một causal rule ổn định.

**Nguồn**

- `part3/Part3.tex`.

### 55:50 - 56:50

**Voice-over**

Một cách kiểm thử là tạo counterfactual pairs.

Ta tạo hai input khác nhau ở bề mặt, nhưng giữ nguyên causal content và label.

Ví dụ, đổi tên riêng, đổi style, đổi thứ tự câu, nhưng đáp án đúng vẫn phải giữ.

Nếu mô hình trả lời khác nhau, nó vi phạm counterfactual consistency.

Bạn có thể xem counterfactual consistency như unit test cho LLM. Trong lập trình, nếu refactor code mà chức năng không đổi, test phải vẫn pass. Trong đánh giá LLM, nếu ta đổi nuisance variable mà label không đổi, mô hình cũng nên giữ câu trả lời.

**Text trên màn hình**

`Counterfactual consistency = cùng nội dung nhân quả, cùng output`

**Visual**

Dùng `part3/figs/counterfactual_consistency.png`.

**Nguồn**

- `part3/Part3.tex`.

### 56:50 - 58:00

**Voice-over**

Robustness vì vậy không chỉ là chống lỗi chính tả hay paraphrase.

Ở mức sâu hơn, robustness là khả năng bám vào cơ chế thật khi môi trường thay đổi.

Đây cũng là lý do causality quan trọng cho AI agents. Khi một hệ thống không chỉ trả lời text, mà còn gọi tool, viết code, đặt lịch, điều khiển hệ thống, thì mỗi hành động của nó là một can thiệp vào thế giới.

Muốn hành động tốt, nó phải dự đoán hậu quả của can thiệp, không chỉ dự đoán token tiếp theo.

**Text trên màn hình**

`Agent hành động = agent can thiệp vào thế giới`

**Visual**

AI agent quan sát môi trường -> chọn action -> môi trường thay đổi.

**Nguồn**

- `part3/Part3.tex`.
- Transcript chương 14, 15.

---

## 58:00 - 60:00 | Tổng kết

### 58:00 - 58:50

**Voice-over**

Hãy tổng kết lại.

LLM rất mạnh vì học pattern từ dữ liệu khổng lồ. Nhưng pattern không đồng nghĩa với cơ chế.

Causal Inference cung cấp cho ta một bộ ngôn ngữ để hỏi sâu hơn:

Ta quan sát thấy gì?

Nếu can thiệp thì điều gì xảy ra?

Nếu trong quá khứ làm khác đi thì kết quả có khác không?

**Text trên màn hình**

`Pattern → Mechanism`

**Visual**

Từ đám mây dữ liệu chuyển thành causal graph.

**Nguồn**

- Tổng hợp.

### 58:50 - 59:35

**Voice-over**

Với LLM, causality giúp ở ba mặt.

Một là reasoning: đánh giá xem mô hình có thật sự suy luận nguyên nhân-kết quả không.

Hai là interpretability: dùng intervention, mediation và activation patching để hiểu hành vi của model.

Ba là robustness: kiểm tra xem mô hình có bám vào causal signal hay chỉ học shortcut.

**Text trên màn hình**

`Reasoning | Interpretability | Robustness`

**Visual**

Ba trụ cột xuất hiện lại như đầu video, nhưng giờ có thêm ví dụ dưới mỗi trụ.

**Nguồn**

- `Part1.pdf`.
- `part2/Part2.tex`.
- `part3/Part3.tex`.

### 59:35 - 60:00

**Voice-over**

Điểm quan trọng nhất là: causality không thay thế LLM.

Nó giúp ta đặt câu hỏi đúng hơn, kiểm thử mô hình tốt hơn, hiểu cơ chế rõ hơn, và xây dựng hệ thống AI đáng tin hơn.

Nếu LLM là cỗ máy học pattern, thì causal inference là lăng kính giúp ta hỏi: pattern đó có phản ánh cơ chế thật không?

**Text trên màn hình**

`Causality là lăng kính để hiểu và kiểm soát LLM`

**Visual**

Mindmap cuối:

`LLM + Causality = reasoning tốt hơn, giải thích tốt hơn, robust hơn`

**Nguồn**

- Tổng hợp.

---

## Ghi chú dựng video

### Chapter markers đề xuất

```text
00:00 Vì sao LLM cần nhân quả?
04:00 LLM mạnh ở đâu và yếu ở đâu?
11:00 Nền tảng Causal Inference
24:00 LLM có suy luận nhân quả được không?
36:00 Black-box behavioral tests
43:00 White-box interpretability
51:00 Robustness
58:00 Tổng kết
```

### Asset có sẵn nên dùng

```text
part2/figs/behavioral_perturbation.png
part2/figs/mediation_toy_hist.png
part2/figs/sae_tradeoff.png
part3/figs/spurious_scatter.png
part3/figs/invariance_bar.png
part3/figs/counterfactual_consistency.png
```

### Các visual cần tạo thêm

```text
1. Chatbot trả lời sai nhưng tự tin.
2. Pattern vs mechanism.
3. Pearl causal hierarchy.
4. DAG mưa, máy phun nước, đường ướt, tai nạn.
5. Observation vs intervention.
6. Counterfactual timeline.
7. LLM + causal tool pipeline.
8. Router cho câu hỏi causal.
9. Activation patching animation.
10. Agent action as intervention.
11. Mindmap tổng kết.
```

### Checklist fact-check trước khi thu voice

- Kiểm tra lại cách viết: NeurIPS, Causal Inference, DAG, SCM, Intervention, Counterfactual, CLadder, Corr2Cause, Sparse Autoencoder.
- Không đưa số liệu benchmark nếu chưa đối chiếu slides/paper.
- Nếu dùng ví dụ pizza/rocks, diễn đạt là ví dụ lỗi AI được nhắc trong tutorial, không mở rộng quá mức.
- Nhắc rõ hình `part2/figs` và `part3/figs` là minh họa nếu không phải số liệu thực nghiệm.
- Không nói SAE tự động tìm được biến nhân quả.
- Không nói activation patching chứng minh tuyệt đối cơ chế thật.
- Không nói LLM hoàn toàn không có khả năng nhân quả; dùng cách nói thận trọng: "chưa ổn định", "cần đánh giá", "có thể nhầm shortcut".
