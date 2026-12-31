<div align="center">

<img src="./assets/hero.svg" width="100%" alt="Harivansh B, software engineer: backend, distributed systems and AI. LeetCode Guardian 2147, ICPC Regionalist 2025 and 2026, former SDE Intern at Barclays." />

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=20&duration=3200&pause=900&color=7AA2F7&center=true&vCenter=true&width=640&height=44&lines=Backend+engineering+and+distributed+systems;FastAPI+%7C+PostgreSQL+%7C+Redis+%7C+Kafka;Distributed+tracing+with+OpenTelemetry;Federated+learning+and+LLM+pipelines" alt="Backend engineering and distributed systems" />

[![Portfolio](https://img.shields.io/badge/Portfolio-1a1b26?style=for-the-badge&logo=vercel&logoColor=7aa2f7)](https://harivansh-b.vercel.app)
[![Resume](https://img.shields.io/badge/Resume-9ece6a?style=for-the-badge)](https://harivansh-b.vercel.app/resume.pdf)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-7aa2f7?style=for-the-badge)](https://www.linkedin.com/in/harivanshb/)
[![Email](https://img.shields.io/badge/Email-1a1b26?style=for-the-badge&logo=gmail&logoColor=f7768e)](mailto:bandaruharivansh@gmail.com)
![Profile views](https://komarev.com/ghpvc/?username=harivansh-b&style=for-the-badge&color=bb9af7&label=Views)

</div>

## 👋 About me

I'm a final-year Computer Science student at **SSN College of Engineering, Chennai** (CGPA **9.205/10**). I like the parts of software you only notice when they fail: caching, rate limits, tracing, and state that has to stay correct.

At **Barclays** I built a Python SDK that adds distributed tracing to microservices. Outside work I compete in programming contests and lead student tech clubs.

| At a glance | |
|:--|:--|
| 🎯 **Role fit** | Software engineer, backend engineer, full-stack engineer |
| 🧠 **Strongest in** | API design, caching, distributed tracing, data structures and algorithms |
| 🎓 **Graduating** | 2027, B.E. Computer Science and Engineering |
| 📍 **Based in** | Chennai, India |

## 💼 Experience

### Software Development Engineer Intern, Barclays

**June 2026 – July 2026** · Python, FastAPI, OpenTelemetry, microservices, observability

- Developed a reusable **Python SDK** with FastAPI and OpenTelemetry that enables **distributed tracing across enterprise microservices**.
- Built APIs and middleware for **automatic instrumentation and trace propagation**, improving observability while reducing integration effort.

## 🚀 Featured projects

### 🔗 TinyLink: URL shortener with analytics and billing

[![Live demo](https://img.shields.io/badge/Live_demo-7aa2f7?style=flat-square)](https://tinylink-plum-psi.vercel.app) [![Code](https://img.shields.io/badge/Code-24283b?style=flat-square&logo=github)](https://github.com/harivansh-b/tinylink)

Custom aliases, QR codes, link expiry and click analytics, with paid plans.

`React` `TypeScript` `FastAPI` `GraphQL` `PostgreSQL` `Redis` `Clerk` `Razorpay`

<details>
<summary><b>Architecture and engineering decisions</b></summary>
<br>

| | |
|:--|:--|
| **Problem** | Redirects must be quick, and links need owners, limits and usage data |
| **Request path** | Rate limit → Redis cache → PostgreSQL → redirect |
| **API design** | GraphQL for the dashboard, REST for redirects, payments and webhooks |
| **Scalability** | Redis caching reduces database load; connections are pooled through PgBouncer |
| **Security** | JWT verification through JWKS, HMAC-SHA256 payment signatures, signed webhooks |

</details>

### 🏥 MedChain: federated learning for medical AI

[![Live demo](https://img.shields.io/badge/Live_demo-7aa2f7?style=flat-square)](https://med-chain-blue.vercel.app) [![Code](https://img.shields.io/badge/Code-24283b?style=flat-square&logo=github)](https://github.com/harivansh-b/MedChain)

Hospitals train a shared diagnostic model without sharing patient records.

`React` `FastAPI` `MongoDB` `Solidity` `Azure Blob Storage` `FedAvg`

<details>
<summary><b>Architecture and engineering decisions</b></summary>
<br>

| | |
|:--|:--|
| **Problem** | Medical data is private and siloed, so it can't simply be pooled for training |
| **Flow** | Local training → validation → anomaly screening → FedAvg → on-chain record |
| **Hard part** | Stopping poisoned updates, using a validation gate and median/MAD outlier detection |
| **Security** | Only weights and metrics are submitted; access is invite-only and role-based |
| **Auditability** | Contributions and reputation changes are recorded by Solidity contracts |

</details>

### 🌾 KisanMitra: agricultural marketplace

[![Frontend](https://img.shields.io/badge/Frontend-24283b?style=flat-square&logo=github)](https://github.com/harivansh-b/KisanMitra-Frontend) [![Backend](https://img.shields.io/badge/Backend-24283b?style=flat-square&logo=github)](https://github.com/harivansh-b/KisanMitra-Backend)

Connects farmers, farmer producer organisations and buyers.

`Next.js` `TypeScript` `FastAPI` `PostgreSQL` `PostGIS` `SQLAlchemy` `Supabase`

<details>
<summary><b>Architecture and engineering decisions</b></summary>
<br>

| | |
|:--|:--|
| **Problem** | Farmers need a direct route to buyers and visibility of market prices |
| **Architecture** | Modular FastAPI service layer with versioned Alembic migrations |
| **Core logic** | Deterministic matching engine and an order state machine |
| **Location** | PostGIS powers a map of nearby participants |
| **AI** | Database-aware SQL chatbot agent |

</details>

### 🛡️ Guardian: offline security assistant for Arm Linux

[![Code](https://img.shields.io/badge/Code-24283b?style=flat-square&logo=github)](https://github.com/harivansh-b/ARM-Hackathon)

Detects SMS scams and network anomalies without needing a cloud service.

`Python` `Llama` `Docker` `ARM64` `PCAP analysis`

<details>
<summary><b>Architecture and engineering decisions</b></summary>
<br>

| | |
|:--|:--|
| **Problem** | Checking private messages for scams shouldn't mean sending them to a cloud |
| **Key decision** | Deterministic detectors own the verdict; the local LLM only explains the evidence |
| **Result** | Multilingual augmentation raised hard-scam recall from 60.0% to 86.7% |
| **Benchmark** | 84.68% attack recall on the held-out UNSW-NB15 partition |

</details>

### More work

| Project | What it does | Stack |
|:--|:--|:--|
| [**Nexus Finance**](https://github.com/harivansh-b/Nexus-Finance) ([demo](https://nexus-finance-olive.vercel.app)) | Budgeting, transactions and analytics, with payments and crypto data | React, Express, MongoDB, Redis |
| [**Eventra**](https://github.com/harivansh-b/Eventra) ([demo](https://eventra-wheat-omega.vercel.app)) | Event registration, payments, check-in and organizer analytics | Vue, Spring Boot, Java |
| [**JD Hub**](https://github.com/harivansh-b/JD-Hub) | Turns job descriptions into validated JSON and searchable embeddings | FastAPI, Groq, Qdrant, Docker |
| [**Mini Compiler**](https://github.com/harivansh-b/Mini-Complier) | Compiles C source to optimized three-address code and target assembly | C, Lex, Yacc |
| [**Chronos**](https://github.com/harivansh-b/Chronos) ([demo](https://harivansh-b.github.io/Chronos/)) | Scroll-driven journey through five 3D eras | Three.js, GSAP |

## 🏆 Competitive programming

<img src="./assets/ratings.svg" width="100%" alt="Contest ratings: LeetCode 2147 Guardian, Codeforces 1516 Specialist, CodeChef 1709 3 star, AtCoder 1288 Cyan" />

| Platform | Highlights |
|:--|:--|
| [**LeetCode**](https://leetcode.com/u/harivansh_b) | 1,700 solved (217 hard), 23 contests, 125-day longest streak |
| [**Codeforces**](https://codeforces.com/profile/harivansh_b) | 557 solved, 24 rated rounds |
| [**CodeChef**](https://www.codechef.com/users/harivansh_b_6) | Best contest rank #180 |
| [**AtCoder**](https://atcoder.jp/users/harivansh_b) | 142 solved, 40 rated contests, best performance 1979 |
| [**GeeksforGeeks**](https://www.geeksforgeeks.org/profile/harivansh_b) | 158 solved, institute rank #7 |
| [**HackerRank**](https://www.hackerrank.com/profile/harivansh_b) | 5-star badges in Python and Java |

<sub>Ratings and counts as of December 2026.</sub>

## 🎖️ Achievements and leadership

- 🏅 **ICPC Regionalist**: Chennai (2026), Chennai and Amritapuri (2025)
- 🛒 **Flipkart GRiD 8.0 Semi-Finalist** (2026)
- 🥇 **Departmental Gold Medalist**, CSE, semesters 3, 4 and 5
- 💡 **SAP Hackfest Regional Finalist** (2025)
- 📊 **Datathon Winner**, SSN College of Engineering (2025)

| Role | Organization | Since |
|:--|:--|:--|
| **President** | NetSy, Networks and Student Research Chapter | Jul 2026 |
| **Webmaster** | Computer Society of India, SSN | Aug 2026 |
| **Event Head** | Association of Computer Engineers, SSN | Jul 2026 |
| **Student Placement and Alumni Representative** | IEEE Computational Intelligence Society, SSN | Jul 2026 |
| **Deputy Lead, Competitive Programming** | SSN Coding Club | Jul 2025 |

## ⚡ Engineering stack

<div align="center">
<img src="https://skillicons.dev/icons?i=python,java,c,js,ts,react,nextjs,vue,tailwind,fastapi,spring,express,flask,graphql,postgres,mongodb,mysql,redis,kafka,docker,linux,git,flutter,sklearn,solidity,threejs&theme=dark&perline=13" alt="Technology icons, listed in the table below" />
</div>

| Area | Technologies |
|:--|:--|
| **Languages** | Python, Java, C, JavaScript, TypeScript, SQL |
| **Backend** | FastAPI, Spring Boot, Express.js, Flask, REST APIs, GraphQL |
| **Frontend and mobile** | React, Next.js, Vue.js, Tailwind CSS, Flutter |
| **Databases** | PostgreSQL, MongoDB, MySQL, Oracle, Redis, Qdrant |
| **Cloud and DevOps** | Docker, Git, Linux, Azure Blob Storage, Vercel, Supabase |
| **Distributed systems** | Apache Kafka, OpenTelemetry, caching, rate limiting, microservices |
| **AI and data** | scikit-learn, federated learning, LLM extraction, embeddings, vector search |
| **Security and payments** | JWT, role-based access control, HMAC verification, Clerk, Razorpay |
| **Blockchain** | Solidity, smart contracts |

## 📈 GitHub activity

<div align="center">

<img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=harivansh-b&theme=tokyonight" width="98%" alt="GitHub contribution summary" />

<img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=harivansh-b&theme=tokyonight" width="48%" alt="Top languages by repository" />
<img src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=harivansh-b&theme=tokyonight" width="48%" alt="GitHub statistics" />

<img src="https://streak-stats.demolab.com/?user=harivansh-b&theme=tokyonight&hide_border=true" alt="GitHub contribution streak" />

<img src="https://github-readme-activity-graph.vercel.app/graph?username=harivansh-b&theme=tokyo-night&hide_border=true&area=true" width="98%" alt="Contribution activity graph" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/harivansh-b/harivansh-b/output/github-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/harivansh-b/harivansh-b/output/github-snake.svg" width="98%" alt="Snake eating my contribution graph" />
</picture>

</div>

<details>
<summary><b>More views: 3D contributions and space shooter</b></summary>
<br>
<div align="center">
<img src="./profile-3d-contrib/profile-night-rainbow.svg" width="98%" alt="3D contribution calendar" />
<img src="./game.gif" width="98%" alt="Space shooter generated from my contributions" />
</div>
</details>

## 🌱 Currently exploring

AI agents and multi-agent systems · RAG · LLM engineering · system design · Kubernetes and cloud native · high-performance distributed systems

## 🤝 Let's connect

I'm happy to talk about backend engineering, distributed systems, AI projects or contest problems. [Email me](mailto:bandaruharivansh@gmail.com), message me on [LinkedIn](https://www.linkedin.com/in/harivanshb/), or [book a call](https://calendly.com/bandaruharivansh).

<div align="center">

> **"Make it correct, make it observable, then make it fast."**

</div>
