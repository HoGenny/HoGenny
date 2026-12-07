<p align="center">
  <img src="assets/banner.webp" width="100%" alt="Hojin Shin · HoGenny · Software Engineering · AI Research" />
</p>

<p align="center">
  <a href="https://singular-clafoutis-fd1e7b.netlify.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg" /><img src="assets/btn-portfolio-light.svg" height="36" alt="Portfolio" /></picture></a>
  <a href="https://ines-lab.eland-caiman.ts.net/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-lab-dark.svg" /><img src="assets/btn-lab-light.svg" height="36" alt="iNES Lab" /></picture></a>
  <a href="mailto:tyui3024@icloud.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg" /><img src="assets/btn-email-light.svg" height="36" alt="tyui3024@icloud.com" /></picture></a>
</p>

가천대학교 컴퓨터공학과에 다니고 있고, 2026년 2월부터 iNES Lab AI팀 학부연구생으로 인공 시각을 연구하고 있습니다. 학·석사 연계과정으로 석사까지 이어서 연구할 계획입니다.

## Research

### 적은 빛 점으로 길을 걷기 위해, 장면에서 무엇을 남길까

<p align="center">
  <img src="assets/research.webp" width="100%" alt="왼쪽: 시뮬레이션 실내 장면, 가운데: 포스핀으로 본 모습, 오른쪽: 각 점이 나타내는 요소(노랑 주요 물체, 분홍 벽·바닥, 초록 다른 물체)" />
  <br />
  <sub>시뮬레이션 실내 장면 · 포스핀으로 본 모습 · 각 점이 나타내는 요소 (노랑 주요 물체, 분홍 벽·바닥, 초록 다른 물체)</sub>
</p>

인공 망막을 쓰는 사람은 세상을 수백 개 정도의 빛 점(phosphene)으로 봅니다. 이렇게 적은 점으로 길을 걸으려면 장면에서 무엇을 남겨야 하는지를 연구하고 있습니다.

처음에는 가장 중요한 물체 하나만 진하게 보여주면 된다고 생각했습니다. 그런데 물체만 덩그러니 떠 있으면 그게 어디에 있는 무엇인지 알아보기 어려웠고, 그래서 지금은 물체와 주변 윤곽을 정해진 점 개수 안에서 어떻게 나눠 담을지를 보고 있습니다.

이 방향의 첫 결과는 AICCC 2026에서 구두 발표합니다. 다음 단계에서는 사람이 매긴 중요도로 남길 정보를 고르는 방법을 실험하고 있습니다.

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark.svg" /><img src="assets/pipeline-light.svg" width="100%" alt="연구 흐름: 장면 데이터 → 중요도 라벨 → 예산 안에서 배분 → 표현과 평가" /></picture>
</p>

## Publications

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

## Projects

연구 밖에서는 모델을 실제로 써 볼 수 있는 서비스로 만드는 프로젝트를 주로 해 왔습니다.

<!--
  프로젝트 사진 넣는 법
  1. 사진을 assets/projects/<이름>.webp 로 저장 (가로 1600px 안팎, 가로:세로 약 2:1 권장, 사진 안에 프로젝트 이름 포함)
  2. 프로젝트 맨 위에 <a href="저장소"><img src="assets/projects/<이름>.webp" width="100%" alt="..." /></a> 한 줄
  3. 설명·태그·링크를 쓰고, 마지막에 빈 줄 + --- 로 구분
-->

<a href="https://github.com/Team-DALM"><img src="assets/projects/dalm.webp" width="100%" alt="DALM: 닮은 순간을 찾아주는 사진 엽서 앱. 사진 매칭 → 닮은 이유 설명 → 엽서 교환" /></a>

**서로 다른 사람이 올린 일상 사진에서 닮은 순간을 찾아, 엽서로 주고받게 해 주는 모바일 앱입니다.** 가천대 P 프로젝트로 5명이 함께 만들고 있으며, 저는 AI 파트를 맡고 있습니다.

- **담당 범위:** 팀과 함께 시스템 아키텍처를 설계하고, 이미지 유사도 매칭 파이프라인을 설계했습니다.
- **핵심 설계:** 점수만 보여주지 않고 두 사진의 어떤 부분이 닮았는지 문장으로 설명하고, 부적절한 사진 필터링과 모델 재학습 방안을 함께 설계했습니다.
- **현재 상태:** 2026.08부터 진행 중.

`Flutter` `FastAPI` `AI 사진 매칭`

[팀 저장소 보기 →](https://github.com/Team-DALM)

---

<a href="https://github.com/HoGenny/university-cloudnative-final-project"><img src="assets/projects/guestbook.webp" width="100%" alt="Serverless AI 방명록: Amazon Comprehend로 글의 감정을 분석해 부정적인 글은 게시를 보류하는 방명록. 글 작성 → 감정 분석 → 게시 또는 보류" /></a>

**서버 없이 AWS 관리형 서비스만으로 만든 방명록입니다.** 글이 올라오면 Amazon Comprehend로 감정을 분석해, 부정적인 글은 게시하지 않고 보류해 둡니다.

- **담당 범위:** 개인 프로젝트. 아키텍처 설계부터 Lambda·API Gateway·DynamoDB·S3 구성까지 전부.
- **핵심 설계:** 작성·조회·좋아요를 Lambda 함수로 나누고, 좋아요 수는 DynamoDB `UpdateCommand`로 원자적으로 올립니다. IAM 권한과 CORS 문제를 직접 해결했습니다.
- **기간:** 2025.11 – 2025.12

`AWS Lambda` `API Gateway` `DynamoDB` `S3` `Comprehend` `Node.js`

[저장소 보기 →](https://github.com/HoGenny/university-cloudnative-final-project)

---

<a href="https://github.com/HoGenny/polioo"><img src="assets/projects/polioo.webp" width="100%" alt="Polioo: 입력만으로 만드는 포트폴리오 페이지. 폼 입력 → HTML 생성 → S3 배포 → 공개 링크" /></a>

**폼에 내용을 입력하면 템플릿에 입혀 포트폴리오 HTML을 만들고, S3에 올려 바로 접속할 수 있는 주소를 주는 서비스입니다.**

- **담당 범위:** 4인 팀 프로젝트에서 백엔드 담당.
- **핵심 구현:** 템플릿 엔진 없이 플레이스홀더 치환 로직을 직접 구현하고, S3 정적 호스팅의 Content-Type·한글 깨짐 문제를 해결했습니다. cheerio로 썸네일을 자동 추출합니다.
- **기간:** 2025.03 – 2025.06

`Node.js` `Express` `MongoDB` `AWS S3` `cheerio`

[서비스 사용해 보기 →](https://meek-medovik-7b99eb.netlify.app/) · [저장소](https://github.com/HoGenny/polioo)

---

<a href="https://github.com/HoGenny/university-nlp-final-project"><img src="assets/projects/korean-qa.webp" width="100%" alt="KLUE 기반 질문응답 시스템: 지문과 질문을 입력하면 정답(세종대왕)을 찾아 주는 Gradio 데모 화면" /></a>

**지문과 질문을 넣으면 지문 안에서 답의 위치를 찾아 주는 한국어 질문응답 모델입니다.** KLUE-MRC로 `beomi/kcbert-base`를 파인튜닝하고 Gradio 데모로 만들었습니다.

- **담당 범위:** 개인 프로젝트 (학기 기말 과제).
- **핵심 구현:** 긴 지문은 sliding window(`doc_stride=128`)로 나눠 처리하고, 정답의 글자 위치를 토큰 위치로 옮기는 로직을 구현했습니다. 검증 손실이 오르는 과적합을 분석해 개선 방향을 정리했습니다.
- **기간:** 2024.05 – 2024.06

`PyTorch` `Hugging Face` `KLUE-MRC` `Gradio`

[저장소 보기 →](https://github.com/HoGenny/university-nlp-final-project)

---

<details>
<summary><strong>그 외 프로젝트</strong></summary>

<br />

- **[GradRoad](https://github.com/HoGenny/gachon-graderoad)** — 선수과목 그래프로 졸업까지의 수강 로드맵을 짜 주는 웹입니다. 위상정렬과 백트래킹으로 학기별 수강 계획을 만듭니다. (2026 · 4인 팀)
- **[Galaxy Defender](https://github.com/HoGenny/javafinal-galaxy-defender)** — Java Swing으로 만든 무한 스테이지 종스크롤 슈팅 게임입니다. Thread 기반 60FPS 게임 루프와 보스 탄막 패턴, Top 5 리더보드를 구현했습니다. (2025 · 개인)
- **[자료구조 코드 모음](https://github.com/HoGenny/university-data-structures)** — 2025년 1학기 자료구조 수업 코드를 주차별로 정리했습니다.

</details>

## Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg" />
  <img src="assets/stack-light.svg" width="100%" alt="Stack · Research·AI: Python, PyTorch, OpenCV, Hugging Face, ProcTHOR, DeepLabCut / Web·Cloud: React, TypeScript, Node.js, Express, MongoDB, AWS, Docker / Tools: Jupyter, Gradio, Linux, Git, Java" />
</picture>

## More

- 제6회 대한민국 신직업·미래직업 아이디어 공모전 (2025): 3인 팀으로 '건물 에너지 효율화 컨설턴트'라는 직업을 제안
