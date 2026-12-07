<p align="center">
  <img src="assets/banner-light.webp#gh-light-mode-only" width="100%" alt="Hojin Shin · HoGenny · Software Engineering · AI Research" />
  <img src="assets/banner-dark.webp#gh-dark-mode-only" width="100%" alt="Hojin Shin · HoGenny · Software Engineering · AI Research" />
</p>

<p align="center">
  <a href="https://singular-clafoutis-fd1e7b.netlify.app/"><img src="assets/btn-portfolio-light.svg#gh-light-mode-only" height="36" alt="Portfolio" /></a>
  <a href="https://singular-clafoutis-fd1e7b.netlify.app/"><img src="assets/btn-portfolio-dark.svg#gh-dark-mode-only" height="36" alt="Portfolio" /></a>
  <a href="https://ines-lab.eland-caiman.ts.net/"><img src="assets/btn-lab-light.svg#gh-light-mode-only" height="36" alt="iNES Lab" /></a>
  <a href="https://ines-lab.eland-caiman.ts.net/"><img src="assets/btn-lab-dark.svg#gh-dark-mode-only" height="36" alt="iNES Lab" /></a>
  <a href="mailto:tyui3024@gachon.ac.kr"><img src="assets/btn-email-light.svg#gh-light-mode-only" height="36" alt="tyui3024@gachon.ac.kr" /></a>
  <a href="mailto:tyui3024@gachon.ac.kr"><img src="assets/btn-email-dark.svg#gh-dark-mode-only" height="36" alt="tyui3024@gachon.ac.kr" /></a>
</p>

안녕하세요, 가천대학교 컴퓨터공학과에 다니고 있는 신호진입니다.

2026년 2월부터 iNES Lab AI팀 학부연구생으로 연구하고 있습니다. 주된 연구는 인공 망막을 쓰는 사람이 적은 빛 점만으로도 길을 걸을 수 있도록, 장면에서 꼭 남겨야 할 정보를 고르는 인공 시각 연구입니다. 그 밖에 척수손상 쥐의 보행 영상을 AI로 채점하는 연구에도 데이터 라벨링으로 참여하고 있습니다. 학·석사 연계과정으로 석사까지 이어서 연구할 계획입니다.

연구실에 들어오기 전부터 웹과 클라우드로 직접 배포해 쓸 수 있는 서비스를 만들어 왔습니다. 그래서 모델의 성능만큼이나 그 모델이 실제로 사람에게 어떻게 쓰일지를 함께 고민하는 편이고, 연구와 개발 양쪽을 잇는 사람이 되는 것이 목표입니다.

<br />

# Research

<p align="center">
  <img src="assets/research-light.webp#gh-light-mode-only" width="100%" alt="적은 빛 점으로 길을 걷기 위해, 장면에서 무엇을 남길까. 시뮬레이션 실내 장면, 포스핀으로 본 모습, 각 점이 나타내는 요소(노랑 주요 물체, 분홍 벽·바닥, 초록 다른 물체). 후속 실험: 장면 데이터 → 중요도 학습 → 점 개수 배분 → 표현과 평가" />
  <img src="assets/research-dark.webp#gh-dark-mode-only" width="100%" alt="적은 빛 점으로 길을 걷기 위해, 장면에서 무엇을 남길까. 시뮬레이션 실내 장면, 포스핀으로 본 모습, 각 점이 나타내는 요소(노랑 주요 물체, 분홍 벽·바닥, 초록 다른 물체). 후속 실험: 장면 데이터 → 중요도 학습 → 점 개수 배분 → 표현과 평가" />
</p>

인공 망막을 쓰는 사람은 세상을 수백 개 정도의 빛 점(phosphene)으로 봅니다. 점이 이렇게 적으면 장면을 그대로 옮길 수 없어서, 길을 걷는 데 필요한 정보를 골라 남겨야 합니다.

처음에는 가장 중요한 물체 하나만 진하게 보여주면 된다고 생각했습니다. 그런데 물체만 덩그러니 떠 있으면 그게 어디에 있는 무엇인지 알아보기 어려웠습니다. 그래서 주요 물체와 벽·바닥 같은 주변 윤곽에 점을 나눠 주는 방식을 만들었고, 이 결과를 AICCC 2026에서 구두 발표합니다.

후속 실험에서는 무엇이 중요한지를 사람이 직접 매긴 데이터로 모델을 학습시키고 있습니다. ProcTHOR 실내 장면에 더해 SANPO 실외 보행 영상까지 다루고, 학습한 중요도에 따라 남길 정보를 골라 실제로 길을 찾는 데 도움이 되는지 행동 실험으로 확인하려 합니다.

---

<p align="center">
  <img src="assets/research-sci-light.webp#gh-light-mode-only" width="100%" alt="척수손상 쥐의 보행 회복 자동 채점. 14개 키포인트 자세 추정, Ladder Rung Test 영상, 좌·우 뒷발의 사건 구간을 프레임 단위로 표시하는 전용 라벨링 도구(발 디딤, 걷다가 빠짐, 멈춘 채 빠짐, 사건 없음)" />
  <img src="assets/research-sci-dark.webp#gh-dark-mode-only" width="100%" alt="척수손상 쥐의 보행 회복 자동 채점. 14개 키포인트 자세 추정, Ladder Rung Test 영상, 좌·우 뒷발의 사건 구간을 프레임 단위로 표시하는 전용 라벨링 도구(발 디딤, 걷다가 빠짐, 멈춘 채 빠짐, 사건 없음)" />
</p>

척수를 다친 쥐가 얼마나 회복했는지는 사다리 위를 걷게 한 영상(Ladder Rung Test)에서 발이 가로대 사이로 빠지는 횟수로 판단합니다. 지금은 사람이 영상을 프레임 단위로 넘기며 세고 있어서, 연구실 선배가 이 채점을 AI로 자동화하는 연구를 진행하고 있고 저는 학습 데이터 라벨링으로 참여하고 있습니다.

연구는 먼저 DeepLabCut으로 쥐의 코부터 꼬리까지 14개 키포인트를 추적합니다. 뒷발만 추적하면 좌우 발이 뒤바뀌거나 좌표가 튀는 문제가 있어 몸 전체를 함께 보도록 했습니다. 그다음 좌·우 뒷다리의 매 프레임을 발 디딤, 걷다가 빠짐, 멈춘 채 빠짐, 사건 없음 네 가지 상태로 나누는데, 멈춘 채 빠지는 경우를 따로 둔 것은 발빠짐을 실제보다 많이 세는 문제를 막기 위해서입니다. 마지막으로 시간 합성곱 모델(MS-TCN)이 프레임마다 상태를 분류해 좌우별 발빠짐 횟수와 비율을 계산하고, 이 결과가 전문가의 수동 채점과 일치하는지 검증합니다.

저는 이 과정에서 전용 라벨링 도구로 영상과 뒷발 궤적을 보며 좌·우 다리의 보행 사건 구간을 하나하나 지정해, 모델 학습과 평가에 쓰이는 데이터셋을 만들고 있습니다. 이 연구의 첫 결과는 2026년 대한전자공학회 하계종합학술대회에서 공저자로 포스터 발표했습니다.

<br />

# Publications

<!-- 행마다 <tbody>를 따로 두면 GitHub의 줄무늬 배경이 생기지 않아 모든 행이 같은 색으로 보인다 -->
<table>
<thead>
<tr><th>Date</th><th align="left">Publication</th><th>Type</th></tr>
</thead>
<tbody>
<tr>
<td align="center">2026.12</td>
<td><p><b>Priority-Weighted Phosphene Allocation to Key Objects and Structural Regions for Retinal Prostheses</b></p><p><b>H. Shin</b>, H. Kim, J. Kim*</p><sub><i>AICCC 2026</i> · 9th Artificial Intelligence and Cloud Computing Conference · Tokyo, Japan</sub></td>
<td align="center">Oral</td>
</tr>
</tbody>
<tbody>
<tr>
<td align="center">2026.06</td>
<td><p><b>Automated Rehabilitation Assessment System for Spinal Cord Injured Rats Using DeepLabCut-Based Ladder Test Analysis</b></p><p>G. Jung, <b>H. Shin</b>, M. Youn, M. Jeon, C. Baek, J. Kim</p><sub><i>IEIE 2026</i> · 2026년 대한전자공학회 하계종합학술대회</sub></td>
<td align="center">Poster</td>
</tr>
</tbody>
</table>

<!--
  ─── 새 논문은 <thead> 바로 아래에 이 블록을 복사해 붙인다 (최신이 위) ───
  링크가 생기면 <sub> 줄 끝에 · <a href="https://doi.org/...">Paper</a> 를 붙인다

<tbody>
<tr>
<td align="center">YYYY.MM</td>
<td><p><b>논문 제목</b></p><p><b>H. Shin</b>, 공저자, 교신저자*</p><sub><i>약칭 연도</i> · 학회 정식 명칭 · 도시, 국가</sub></td>
<td align="center">Oral</td>
</tr>
</tbody>

  저널이면 <sub> 줄을 <i>저널명</i> · vol. X, no. Y, pp. Z–W 로, Type을 Journal (SCIE) 로
-->

<br />

# Projects

<!--
  프로젝트 사진 넣는 법
  1. 사진을 assets/projects/<이름>-light.webp, <이름>-dark.webp 두 장으로 저장 (가로 1600px 안팎, 가로:세로 약 2:1 권장, 사진 안에 프로젝트 이름 포함)
  2. 프로젝트 맨 위에 <a href="저장소"><img src="assets/projects/<이름>-light.webp#gh-light-mode-only" ... /></a> 와 -dark.webp#gh-dark-mode-only 줄을 나란히
  3. 설명·태그·링크를 쓰고, 마지막에 빈 줄 + --- 로 구분
-->

<a href="https://github.com/Team-DALM"><img src="assets/projects/dalm-light.webp#gh-light-mode-only" width="100%" alt="DALM: 닮은 순간을 찾아주는 사진 엽서 앱. 사진 매칭 → 닮은 이유 설명 → 엽서 교환" /></a>
<a href="https://github.com/Team-DALM"><img src="assets/projects/dalm-dark.webp#gh-dark-mode-only" width="100%" alt="DALM: 닮은 순간을 찾아주는 사진 엽서 앱. 사진 매칭 → 닮은 이유 설명 → 엽서 교환" /></a>

**서로 다른 사람이 올린 일상 사진에서 닮은 순간을 찾아, 엽서로 주고받게 해 주는 모바일 앱입니다.** 2026년 8월부터 가천대 P 프로젝트로 5명이 함께 만들고 있으며, 저는 AI 파트를 맡고 있습니다.

팀과 함께 전체 시스템 아키텍처를 설계했고, 그중 두 사진이 얼마나 닮았는지 판단하는 이미지 유사도 매칭 파이프라인을 설계했습니다. 매칭 결과를 점수 하나로만 보여 주면 왜 닮았는지 알 수 없기 때문에, 두 사진의 어떤 부분이 닮았는지를 문장으로 설명해 주도록 했습니다. 여러 사람이 사진을 올리는 서비스인 만큼 부적절한 사진을 걸러 내는 필터링과, 서비스가 쌓인 데이터로 모델을 다시 학습시키는 방안도 함께 설계했습니다.

`Flutter` `FastAPI` `AI 사진 매칭`

[팀 저장소 보기 →](https://github.com/Team-DALM)

---

<a href="https://github.com/HoGenny/javafinal-galaxy-defender"><img src="assets/projects/galaxy-defender-light.webp#gh-light-mode-only" width="100%" alt="Galaxy Defender: Java Swing으로 만든 무한 스테이지 종스크롤 슈팅 게임. 스테이지 전환, 보스전, Top 5 리더보드 화면" /></a>
<a href="https://github.com/HoGenny/javafinal-galaxy-defender"><img src="assets/projects/galaxy-defender-dark.webp#gh-dark-mode-only" width="100%" alt="Galaxy Defender: Java Swing으로 만든 무한 스테이지 종스크롤 슈팅 게임. 스테이지 전환, 보스전, Top 5 리더보드 화면" /></a>

**Java Swing으로 만든 종스크롤 슈팅 게임입니다.** 2025년 12월에 혼자 만든 프로젝트로, 게임 루프와 엔티티 구조부터 보스 패턴, 점수 저장까지 직접 설계했습니다.

일정 점수를 넘으면 보스가 나오고, 보스를 잡으면 다음 스테이지로 넘어가는 구조라 스테이지가 끝없이 이어집니다. 게임은 별도 스레드에서 약 60FPS로 입력, 갱신, 렌더링을 반복하는 게임 루프로 돌아가고, 스테이지가 오를수록 적이 더 자주 나오고 난이도도 올라갑니다. 보스의 탄막은 시간이 지남에 따라 부채꼴, 조준, 원형 패턴으로 바뀌어 같은 보스전이라도 단계마다 다르게 피해야 합니다.

점수는 이니셜과 함께 파일에 저장되어 게임을 다시 켜도 Top 5 리더보드가 유지됩니다. 또 이미지나 사운드 파일이 없거나 불러오지 못하는 상황에서도 게임이 멈추지 않도록 예외 처리와 대체 렌더링을 넣었습니다.

`Java` `Swing` `AWT` `javax.sound`

[저장소 보기 →](https://github.com/HoGenny/javafinal-galaxy-defender)

---

<a href="https://github.com/HoGenny/university-cloudnative-final-project"><img src="assets/projects/guestbook-light.webp#gh-light-mode-only" width="100%" alt="Serverless AI 방명록: Amazon Comprehend로 글의 감정을 분석해 부정적인 글은 게시를 보류하는 방명록. 글 작성 → 감정 분석 → 게시 또는 보류" /></a>
<a href="https://github.com/HoGenny/university-cloudnative-final-project"><img src="assets/projects/guestbook-dark.webp#gh-dark-mode-only" width="100%" alt="Serverless AI 방명록: Amazon Comprehend로 글의 감정을 분석해 부정적인 글은 게시를 보류하는 방명록. 글 작성 → 감정 분석 → 게시 또는 보류" /></a>

**서버 없이 AWS 관리형 서비스만으로 만든 방명록입니다.** 2025년 11월부터 12월까지 클라우드 네이티브 수업의 개인 프로젝트로, 아키텍처 설계부터 Lambda, API Gateway, DynamoDB, S3 구성까지 직접 했습니다.

글이 올라오면 Amazon Comprehend로 감정을 분석해, 부정적인 글은 바로 게시하지 않고 보류해 둡니다. 글 작성, 조회, 좋아요는 각각 별도의 Lambda 함수로 나눴고, 여러 사람이 동시에 좋아요를 눌러도 수가 틀어지지 않도록 DynamoDB `UpdateCommand`로 원자적으로 올리게 했습니다. 정적 페이지는 S3에서 서비스하고, 배포하면서 부딪힌 IAM 권한과 CORS 문제도 직접 해결했습니다.

`AWS Lambda` `API Gateway` `DynamoDB` `S3` `Comprehend` `Node.js`

[저장소 보기 →](https://github.com/HoGenny/university-cloudnative-final-project)

---

<a href="https://github.com/HoGenny/polioo"><img src="assets/projects/polioo-light.webp#gh-light-mode-only" width="100%" alt="Polioo: 입력만으로 만드는 포트폴리오 페이지. 폼 입력 → HTML 생성 → S3 배포 → 공개 링크" /></a>
<a href="https://github.com/HoGenny/polioo"><img src="assets/projects/polioo-dark.webp#gh-dark-mode-only" width="100%" alt="Polioo: 입력만으로 만드는 포트폴리오 페이지. 폼 입력 → HTML 생성 → S3 배포 → 공개 링크" /></a>

**폼에 내용을 입력하면 템플릿에 입혀 포트폴리오 HTML을 만들고, S3에 올려 바로 접속할 수 있는 주소를 주는 서비스입니다.** 2025년 3월부터 6월까지 4인 팀으로 진행했고, 저는 백엔드를 맡아 API와 HTML 생성·배포 로직을 구현했습니다.

템플릿 엔진을 쓰지 않고, 사용자가 입력한 내용을 템플릿의 자리 표시자에 채워 넣는 치환 로직을 직접 만들었습니다. 만든 HTML을 S3 정적 호스팅에 올리는 과정에서 Content-Type이 맞지 않거나 한글이 깨지는 문제가 있었는데, 이를 해결해 생성된 페이지가 바로 제대로 열리도록 했습니다. 포트폴리오 목록에 보여 줄 썸네일은 cheerio로 생성된 HTML에서 자동으로 뽑아 오도록 했습니다.

`Node.js` `Express` `MongoDB` `AWS S3` `cheerio`

[서비스 사용해 보기 →](https://meek-medovik-7b99eb.netlify.app/) · [저장소](https://github.com/HoGenny/polioo)

---

<a href="https://github.com/HoGenny/university-nlp-final-project"><img src="assets/projects/korean-qa-light.webp#gh-light-mode-only" width="100%" alt="KLUE 기반 질문응답 시스템: 지문과 질문을 입력하면 정답(세종대왕)을 찾아 주는 Gradio 데모 화면" /></a>
<a href="https://github.com/HoGenny/university-nlp-final-project"><img src="assets/projects/korean-qa-dark.webp#gh-dark-mode-only" width="100%" alt="KLUE 기반 질문응답 시스템: 지문과 질문을 입력하면 정답(세종대왕)을 찾아 주는 Gradio 데모 화면" /></a>

**지문과 질문을 넣으면 지문 안에서 답의 위치를 찾아 주는 한국어 질문응답 모델입니다.** 2024년 5월부터 6월까지 자연어처리 수업 기말 과제로 진행한 개인 프로젝트로, 데이터 전처리부터 학습, 데모까지 혼자 구현했습니다.

KLUE-MRC 데이터셋으로 `beomi/kcbert-base` 모델을 파인튜닝했습니다. 모델이 한 번에 읽을 수 있는 길이보다 긴 지문은 sliding window(`doc_stride=128`)로 겹치게 나눠 처리했고, 데이터에 글자 위치로 적힌 정답을 모델이 다루는 토큰 위치로 옮기는 로직을 구현했습니다. 학습 중 검증 손실이 다시 오르는 과적합을 분석해 개선 방향을 정리했고, 완성한 모델은 Gradio로 지문과 질문을 넣어 바로 써 볼 수 있는 데모로 만들었습니다.

`PyTorch` `Hugging Face` `KLUE-MRC` `Gradio`

[저장소 보기 →](https://github.com/HoGenny/university-nlp-final-project)

---

<details>
<summary><strong>그 외 프로젝트</strong></summary>

<br />

- **[GradRoad](https://github.com/HoGenny/gachon-graderoad)** — 선수과목 그래프로 졸업까지의 수강 로드맵을 짜 주는 웹입니다. 위상정렬과 백트래킹으로 학기별 수강 계획을 만듭니다. (2026 · 4인 팀)
- **[자료구조 코드 모음](https://github.com/HoGenny/university-data-structures)** — 2025년 1학기 자료구조 수업 코드를 주차별로 정리했습니다.

</details>

<br />

# Stack

<!-- #gh-light-mode-only / #gh-dark-mode-only: OS 설정이 아니라 GitHub 테마에 맞춰 한쪽만 보인다 -->
<img src="assets/stack-light.png#gh-light-mode-only" width="100%" alt="Stack · Research·AI: Python, PyTorch, OpenCV, Hugging Face, ProcTHOR, DeepLabCut / Web·Cloud: React, TypeScript, Node.js, Express, MongoDB, AWS, Docker / Tools: Jupyter, Gradio, Linux, Git, Java" />
<img src="assets/stack-dark.png#gh-dark-mode-only" width="100%" alt="Stack · Research·AI: Python, PyTorch, OpenCV, Hugging Face, ProcTHOR, DeepLabCut / Web·Cloud: React, TypeScript, Node.js, Express, MongoDB, AWS, Docker / Tools: Jupyter, Gradio, Linux, Git, Java" />

<br />

<!-- .github/workflows/snake.yml 이 매일 output 브랜치에 새로 만든다 -->
<img src="https://raw.githubusercontent.com/HoGenny/HoGenny/output/snake-light.svg#gh-light-mode-only" width="100%" alt="기여 그래프를 지나가는 뱀 애니메이션" />
<img src="https://raw.githubusercontent.com/HoGenny/HoGenny/output/snake-dark.svg#gh-dark-mode-only" width="100%" alt="기여 그래프를 지나가는 뱀 애니메이션" />

<br />

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=HoGenny&label=Profile%20views&color=6366f1&style=flat-square" alt="Profile views" />
  <a href="https://github.com/HoGenny?tab=followers"><img src="https://img.shields.io/github/followers/HoGenny?style=flat-square&label=Followers&color=6366f1" alt="Followers" /></a>
  <a href="https://github.com/HoGenny?tab=repositories"><img src="https://img.shields.io/github/stars/HoGenny?style=flat-square&label=Stars&color=6366f1" alt="Stars" /></a>
  <a href="https://github.com/HoGenny?tab=repositories"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2FHoGenny&query=%24.public_repos&label=Repos&color=6366f1&style=flat-square" alt="Public repos" /></a>
</p>
