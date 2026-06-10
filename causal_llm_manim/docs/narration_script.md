# Narration Script - Causality for Large Language Models

> Đây là script thuyết minh bám theo code Manim. Có thể đọc với tốc độ chậm rãi 130-150 từ/phút để đạt khoảng 20-25 phút.

## Act 1 - Vì sao cần causality cho LLM?

Các mô hình ngôn ngữ lớn hiện nay có thể viết văn, trả lời câu hỏi, lập trình và hỗ trợ ra quyết định trong nhiều lĩnh vực. Nhưng chúng vẫn gặp một vấn đề lớn: độ tin cậy. Một ví dụ nổi tiếng là hệ thống AI từng gợi ý trộn keo dán không độc vào nước sốt để phô mai dính hơn trên pizza. Một ví dụ khác là việc hệ thống nhầm nội dung châm biếm về ăn đá thành lời khuyên thật.

Vấn đề này không chỉ là sai factual đơn giản. Nó cho thấy LLM có thể bắt chước mẫu câu trên Internet mà không thật sự hiểu cơ chế vận hành của thế giới. Tutorial NeurIPS 2024 gọi đây là một động lực chính để nghiên cứu causality cho LLMs.

Khi LLM nhận một câu hỏi, ta có thể hình dung ba mức xử lý. Mức đầu là direct generation: mô hình trả lời trực tiếp từ tham số. Mức thứ hai là LLM cộng với RAG: mô hình truy xuất nguồn bên ngoài rồi tổng hợp câu trả lời. Mức thứ ba là LLM với structured hoặc formal reasoning: mô hình dùng graph, công cụ, code hoặc causal inference để suy luận có cấu trúc.

RAG có thể giảm hallucination, nhưng vẫn chưa trả lời câu hỏi: nên tin nguồn nào, và nguồn đó có chứng minh quan hệ nhân quả không? Vì vậy, causality là bước tiếp theo để LLM không chỉ nói điều nghe có vẻ hợp lý, mà còn biết hỏi: nếu ta can thiệp vào nguyên nhân, kết quả có thay đổi không?

Ví dụ doanh số kem và số vụ cá mập tấn công thường tăng cùng nhau. Nếu chỉ học correlation, mô hình có thể kết luận kem gây ra cá mập tấn công. Nhưng sự thật là mùa hè làm cả hai tăng: trời nóng khiến nhiều người mua kem và nhiều người đi biển. Mùa hè là confounder. Đây là ranh giới giữa correlation và causation.

## Act 2 - Causal graph

Để nói về nhân quả, tutorial dùng ngôn ngữ causal graph. Một causal graph có các node là biến ngẫu nhiên, và các mũi tên có hướng biểu diễn liên kết nhân quả trực tiếp. Nếu có X mũi tên sang Y, ta nói X trực tiếp gây ra Y, X là parent của Y, và Y là child của X.

Một ý tưởng trung tâm là Independent Causal Mechanisms. Phân phối chung của các biến có thể được phân rã theo cha mẹ nhân quả của từng biến: mỗi biến phụ thuộc vào các nguyên nhân trực tiếp của nó. Điều này khác với một phân rã xác suất tùy ý. Trong causal factorization, mỗi cơ chế địa phương có ý nghĩa nhân quả và có thể được can thiệp độc lập.

Ví dụ, location ảnh hưởng đến rainfall và sun hours. Rainfall và sun hours ảnh hưởng đến plant growth. Ta có thể viết phân phối như P(Location) nhân P(Rainfall | Location) nhân P(Sun | Location) nhân P(Growth | Rainfall, Sun). Đây là một cách nhìn modular: thay đổi cơ chế mưa hoặc nắng không nhất thiết thay đổi cơ chế cây phát triển.

Có ba cấu trúc cơ bản. Chain: A gây B, B gây C. B là mediator. Fork: A gây ra cả B và C. A là confounder, làm B và C tương quan dù B không gây C. Collider: A và B cùng gây C. Điều nguy hiểm là khi ta condition trên collider C, hai nguyên nhân A và B vốn độc lập có thể trở nên phụ thuộc.

Ví dụ xe không nổ máy có thể do hết xăng hoặc hỏng ắc-quy. Bình thường hai nguyên nhân này độc lập. Nhưng nếu đã biết xe không nổ máy, và biết bình xăng vẫn đầy, ta sẽ tin hơn rằng ắc-quy hỏng. Quan sát collider đã mở ra một đường phụ thuộc.

## Act 3 - Intervention và Simpson's Paradox

Phần quan trọng nhất của causality là phân biệt nhìn và làm. P(Y | X) là xác suất Y khi ta quan sát X. P(Y | do(X)) là xác suất Y khi ta chủ động can thiệp đặt X xảy ra. Hai đại lượng này không giống nhau nếu có confounder.

Can thiệp tương đương graph surgery. Khi ta do(X=x), ta cắt các mũi tên đi vào X, đặt X bằng giá trị mong muốn, rồi quan sát ảnh hưởng truyền xuống các biến con.

Simpson's paradox minh họa vì sao nhìn tổng thể có thể sai. Trong dữ liệu điều trị sỏi thận, nếu nhìn aggregate, phương pháp B có tỷ lệ thành công cao hơn A. Nhưng khi tách theo kích thước sỏi, phương pháp A tốt hơn B ở cả nhóm sỏi nhỏ và nhóm sỏi lớn. Điều này xảy ra vì kích thước sỏi là confounder: bác sĩ thường dùng A cho ca khó hơn, nên tỷ lệ tổng thể của A bị kéo xuống.

Một LLM chỉ đọc bảng tổng thể có thể khuyên chọn B. Nhưng một hệ thống có tư duy nhân quả sẽ nhận ra cần kiểm soát confounder và so sánh trong từng nhóm phù hợp.

## Act 4 - Đánh giá causal reasoning trong LLM

Tutorial phân biệt hai loại năng lực. Knowledge-based causal reasoning là việc mô hình biết quan hệ nhân quả phổ biến, ví dụ hút thuốc gây ung thư. Formal causal reasoning là khả năng áp dụng quy tắc đồ thị, intervention, backdoor adjustment, collider bias và counterfactuals cho các tình huống mới.

Các benchmark như Corr2Cause và CLadder kiểm tra xem LLM có thể suy luận từ correlation đến causal structure hay không. Kết quả thường không đồng đều. LLM có thể trả lời tốt khi quan hệ nhân quả quen thuộc xuất hiện trong dữ liệu huấn luyện, nhưng yếu hơn khi phải áp dụng luật hình thức trên graph lạ.

Chain-of-thought giúp mô hình trình bày lý luận mạch lạc hơn, nhưng không đảm bảo đúng. Một lời giải nghe thuyết phục vẫn có thể chọn sai graph, condition sai biến, hoặc tính sai hiệu ứng nhân quả.

## Act 5 - Causally understanding LLMs

Causality không chỉ giúp LLM hiểu thế giới, mà còn giúp con người hiểu LLM. Với black-box causal behavioral tests, ta không mở mô hình ra. Ta thay đổi prompt có kiểm soát và quan sát output thay đổi ra sao.

Với white-box tests, ta nhìn vào computation graph của neural network. Mỗi layer, attention head hoặc activation có thể xem như một biến trong một causal graph tính toán. Khi can thiệp vào activation và output thay đổi, ta có bằng chứng rằng activation đó có vai trò nhân quả.

Activation patching là một ví dụ. Ta chạy mô hình với input sạch và input bị nhiễu. Sau đó lấy activation từ clean run vá vào corrupt run. Nếu output được sửa, activation được vá là một mediator quan trọng trong cơ chế tính toán.

Ví dụ prompt giả định thủ đô Pháp là London tạo ra xung đột giữa factual mechanism thúc đẩy câu trả lời Paris và copy mechanism thúc đẩy câu trả lời London từ context. Causal analysis có thể giúp xác định attention heads hoặc features chịu trách nhiệm cho từng cơ chế.

Sparse Autoencoder là công cụ để tách activation dày đặc thành các đặc trưng thưa dễ diễn giải hơn. Các feature này có thể tương ứng với bias, toxicity, factuality hoặc copying. Khi biết feature nào có vai trò nhân quả, ta có thể can thiệp trực tiếp hơn thay vì chỉ lọc output.

## Act 6 - Mediation, abstraction và tổng kết

Causal mediation analysis phân tách hiệu ứng từ input X đến output Y thành hiệu ứng trực tiếp và hiệu ứng gián tiếp qua mediator M. TCE là total causal effect, NDE là natural direct effect, và NIE là natural indirect effect. Trong LLM, mediator có thể là neuron, activation, attention head hoặc feature.

Causal abstraction tìm cách nối computation-level graph rất lớn với concept-level graph mà con người hiểu được. Mục tiêu không chỉ là biết neuron nào sáng lên, mà là hiểu cơ chế trừu tượng nào đang tạo ra hành vi mô hình.

Tóm lại, causality có hai vai trò. Causality for LLMs giúp LLM suy luận đáng tin cậy hơn về thế giới. Causality of LLMs giúp ta hiểu và can thiệp vào bên trong LLM. Đây là cây cầu nối dữ liệu quá khứ, cơ chế nhân quả và hành động an toàn trong tương lai.
