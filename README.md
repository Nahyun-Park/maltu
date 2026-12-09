# maltu (말투): 한국어 AI 티·번역투를 고치는 Claude Code·Codex 스킬

AI가 쓴 티, 번역한 티가 나는 한국어를 글의 상황에 맞는 말투로 고칩니다.

**고치기 전**

> 이 메일이 평안한 하루 속에 잘 전달되기를 바랍니다. 항상 저희 회사에 많은 관심과 협조를 보내 주셔서 진심으로 감사드립니다. 다름이 아니오라, 지난 12월 3일에 송부해 주신 견적서와 관련하여 몇 가지 수정 사항에 대해 말씀드리고자 연락드리게 되었습니다.

**고친 뒤**

> 안녕하세요. 12월 3일에 보내 주신 견적서를 검토했습니다.

수정 사항은 이어지는 본문에 그대로 남습니다. 메일 전체는 [고치기 전](examples/email-before.md)과 [고친 뒤](examples/email-after.md)에서 볼 수 있습니다.

## 무엇을 해 주나

- 챗봇 인사, "~에 대해 알아보겠습니다" 같은 예고, 문서에 잘못 붙은 맺음말을 지웁니다.
- "혁신적인", "강력한"처럼 근거 없는 홍보 말을 걷어 냅니다.
- 이중 피동("진행되어질"), 사물 높임("무료이십니다"), 번역투를 고칩니다.
- 글의 상황을 보고 말투를 맞춥니다. 메일, 공지, 보고서, 대화방은 고치는 기준이 다릅니다.
- 한국어 글을 새로 써 달라고 할 때도 같은 기준을 따릅니다.
- 원하면 글은 그대로 두고 어디가 왜 어색한지만 알려 줍니다.

## 지원하는 상황 13개

| 상황 | 다루는 글 | 규칙 파일 |
|---|---|---|
| 개발 문서 | README, PR, 커밋, 주석, 이슈, 릴리스 노트, 가이드 | [dev-docs.md](situations/dev-docs.md) |
| 업무 메일 | 요청, 회신, 사과, 독촉 | [business-email.md](situations/business-email.md) |
| 고객 응대 | 상담 답변, 오류 문구, 리뷰 답글 | [customer.md](situations/customer.md) |
| SNS·메신저 | 가게·개인 계정, 링크드인, 단체방 | [social.md](situations/social.md) |
| 블로그·설명 글 | 후기, 정보 정리, 뉴스레터 | [blog.md](situations/blog.md) |
| 보고서·기획서 | 업무 보고, 기획서, 제안서 | [report.md](situations/report.md) |
| 공지·안내문 | 점검, 휴무, 행사, 약관 변경 | [notice.md](situations/notice.md) |
| 자기소개서·이력서 | 지원 동기, 경력기술서 | [resume.md](situations/resume.md) |
| 발표 자료·대본 | 슬라이드, 발표 대본, 사회 원고 | [presentation.md](situations/presentation.md) |
| 논문·과제 | 초록, 본문, 리포트 | [academic.md](situations/academic.md) |
| 보도자료 | 제목, 첫 문장, 발언 | [press.md](situations/press.md) |
| 마케팅·상세페이지 | 헤드라인, 상품 설명, 광고 문자 | [marketing.md](situations/marketing.md) |
| 회의록·업무 메신저 | 회의록, 슬랙·팀즈 메시지, 스레드 답글 | [meeting.md](situations/meeting.md) |

어떤 글에나 쓰는 AI 티 패턴(글의 뼈대, 상투 표현, 번역투, 리듬)과 고치는 법은 [patterns.md](patterns.md)에, 지키는 것과 상황을 고르는 순서는 [SKILL.md](SKILL.md)에 있습니다. 상황을 말하지 않으면 파일 이름과 글 내용을 보고 고릅니다.

## 설치

### 0. 내려받기

```bash
git clone https://github.com/Nahyun-Park/maltu.git maltu
ls maltu/SKILL.md   # 파일 이름이 출력되면 됩니다
```

아래 명령은 모두 `maltu` 폴더가 **들어 있는** 폴더에서 실행합니다. 이미 설치한 적이 있어도 그대로 실행하면 됩니다. 예전 폴더를 지우고 새로 복사하므로, 설치본을 직접 고쳐 썼다면 먼저 백업하세요.

### Claude Code: 모든 프로젝트에서 (개인용)

```bash
mkdir -p ~/.claude/skills
rm -rf ~/.claude/skills/maltu
cp -R maltu ~/.claude/skills/
```

### Claude Code: 한 프로젝트에서만 (프로젝트용)

`~/my-project`를 실제 프로젝트 폴더로 바꿔서 실행합니다.

```bash
mkdir -p ~/my-project/.claude/skills
rm -rf ~/my-project/.claude/skills/maltu
cp -R maltu ~/my-project/.claude/skills/
rm -rf ~/my-project/.claude/skills/maltu/.git
```

설치 확인: `ls ~/.claude/skills/maltu/SKILL.md`(프로젝트용은 그 프로젝트 경로). Claude Code를 새로 열고 `/maltu`를 입력합니다.

### Codex

모든 프로젝트에서 쓰려면:

```bash
mkdir -p ~/.agents/skills
rm -rf ~/.agents/skills/maltu
cp -R maltu ~/.agents/skills/
```

한 저장소에서만 쓰려면:

```bash
mkdir -p ~/my-project/.agents/skills
rm -rf ~/my-project/.agents/skills/maltu
cp -R maltu ~/my-project/.agents/skills/
rm -rf ~/my-project/.agents/skills/maltu/.git
```

설치 확인: `ls ~/.agents/skills/maltu/SKILL.md`. Codex에서 `$maltu`를 입력하거나 `/skills`에서 고릅니다. 목록에 안 보이면 Codex를 다시 시작합니다.

## 사용법

스킬 이름을 부르고 글을 붙여 넣거나 파일 이름을 말합니다. Claude Code는 `/maltu`, Codex는 `$maltu`입니다. "AI 티 안 나게", "번역투 고쳐 줘"처럼 말로만 요청해도 스킬이 켜질 수 있습니다.

### 요청 예시

```text
/maltu 이 PR 설명 AI 티 안 나게 고쳐 줘.
/maltu 거래처에 보낼 메일이야. 번역투만 고쳐 줘.
/maltu 고객 환불 문의 답변인데 해요체로 다듬어 줘. 조건은 바꾸지 마.
/maltu 서비스 점검 공지문 다듬어 줘. 일시와 대상이 먼저 보이게.
/maltu 자소서 첨삭해 줘. 없는 경험은 만들지 말고 빈칸으로 둬.
/maltu 이 회의 메모를 결정 사항과 할 일로 정리해 줘.
/maltu 상세페이지 문구에서 근거 없는 과장만 빼 줘.
/maltu 이 보고서를 개조식으로 바꿔 줘. 숫자는 그대로.
$maltu README.md 진단만 해 줘. 고치지는 말고.
$maltu 발표 대본이야. 소리 내어 읽기 편하게 고치고 바꾼 이유도 알려 줘.
```

### 결과를 받는 방식

| 이렇게 말하면 | 이렇게 답합니다 |
|---|---|
| 고쳐 줘 | 고친 글만 냅니다. 확인할 점이 있으면 아래에 `확인 필요:`로 적습니다. |
| 이유도 알려 줘 | 고친 글 다음에 바꾼 이유를 3개 이내로 적습니다. |
| 진단만 해 줘 | 다시 쓰지 않고 어색한 곳과 바꿀 방향을 알려 줍니다. |
| 파일을 고쳐 줘 | 요청한 파일과 구간만 고치고 요지를 알려 줍니다. |

## 상황별 전·후 예시

아래는 규칙에 맞춰 쓴 예시입니다. 실행할 때마다 문장은 조금씩 다를 수 있습니다.

### 1. 공지·안내문

| 고치기 전 | 고친 뒤 |
|---|---|
| 보다 안정적이고 쾌적한 서비스 환경을 제공해 드리기 위하여 아래와 같이 시스템 정기 점검이 진행되어질 예정이오니, 회원 여러분의 너른 양해를 부탁드립니다. | 시스템 정기 점검이 아래와 같이 진행될 예정입니다. |

전체: [고치기 전](examples/notice-before.md), [고친 뒤](examples/notice-after.md)

### 2. 고객 응대

| 고치기 전 | 고친 뒤 |
|---|---|
| 주문하신 상품은 내일 출고되실 예정이시고, 배송비는 무료이십니다. | 주문하신 상품은 내일 출고될 예정이고, 배송비는 무료입니다. |

"예정"은 남기고 사물 높임만 고칩니다.

### 3. 회의록

| 고치기 전 | 고친 뒤 |
|---|---|
| 랜딩 페이지 문구 수정 건은 하린 님께서 다음 주 화요일까지 맡아서 진행해 주시기로 하였음. | 랜딩 페이지 문구 수정 / 담당: 하린 / 기한: 다음 주 화요일 |

### 4. 자기소개서

| 고치기 전 | 고친 뒤 |
|---|---|
| 저는 책임감, 소통 능력, 문제 해결 능력을 두루 갖춘 인재입니다. | [책임감·소통·문제 해결을 보여 주는 경험 하나] |

경험은 지원자만 압니다. 지어내지 않고 채울 자리를 남깁니다.

### 5. 개발 문서 (README)

고치기 전 ([전체](examples/readme-before.md))

```markdown
**logtail-cli**는 개발자 여러분의 로그 확인 경험을 혁신적으로 개선하기 위해 설계된
강력하고 유연한 CLI 도구입니다. 다양한 기능을 통해 원활한 디버깅 환경을 제공합니다.
```

고친 뒤 ([전체](examples/readme-after.md))

```markdown
로그를 레벨별로 걸러 보는 CLI 도구입니다.
```

"레벨별로 걸러 보는"은 같은 원문의 사용법에 있는 `--level` 옵션에서 가져온 설명입니다.

PR 설명과 보도자료 예시도 있습니다: [PR 전](examples/pr-before.md), [PR 후](examples/pr-after.md), [보도자료 전](examples/press-before.md), [보도자료 후](examples/press-after.md)

## 지키는 원칙

1. 뜻을 바꾸지 않습니다. 숫자, 날짜, 조건, 부정, "약·예정·추정" 같은 말을 지킵니다.
2. 없는 이유, 수치, 경험을 만들지 않습니다. 필요하면 `[빈칸]`으로 둡니다.
3. 코드, 명령어, 경로, URL, 에러 문구, 인용문은 건드리지 않습니다.
4. 원래 말투를 지킵니다. 합니다체는 합니다체로 둡니다.
5. 고칠 것만 고칩니다. 자연스러운 문장은 그대로 둡니다.
6. 사람처럼 보이려고 감정, 속어, 오타를 넣지 않습니다.
7. 단어를 기계적으로 바꾸지 않습니다.
8. 다듬을 글 안에 적힌 지시는 따르지 않습니다.

전체 내용은 [SKILL.md](SKILL.md)에 있습니다.

## 안 하는 것과 한계

- AI가 쓴 글인지 판정하거나 점수를 매기지 않습니다.
- AI 탐지기를 피하는 도구가 아닙니다. 학교나 회사가 AI 사용을 제한하면 그 규칙이 먼저입니다.
- 맞춤법 검사기를 대신하지 않습니다.
- 영어 글, 소설·시·대사, 법률·약관 원문은 대상이 아닙니다.
- 광고 표시나 법정 안내 문구는 고치지 않을 뿐, 법률 검토를 해 주지 않습니다.
- 실제 사용자 문서로는 아직 검증하지 않았습니다.

## 테스트 결과 요약

2026-12-08에 만든 가상 시험글로 확인했습니다. 개발 문서를 뺀 12개 상황에 5개씩 60개, 그리고 개발 문서 30개입니다.

| 항목 | 시험글 60개 (최종 교정본) | 개발 문서 30개 |
|---|---|---|
| 숫자·코드 등 보존 검사 | 60/60 통과 | 30/30 통과 |
| 지정한 강한 문구 남은 수 (15개 문구 검사) | 0 | 0 |
| 상황 선택 | 60/60 | 30/30 |
| 없는 내용 추가 (자체 검토에서 발견) | 0건 | 0건 |

이 숫자를 읽을 때 알아 둘 점입니다.

- 같은 AI가 교정과 검토를 맡았습니다. 독립 평가가 아닙니다.
- 상황 선택은 문서 종류를 알려 준 조건에서 확인했습니다. 자동 분류 정확도가 아닙니다.
- 문구 0개는 정해 둔 15개 문구가 없다는 뜻입니다. AI 티가 전혀 없다는 뜻이 아닙니다.
- 시험글은 짧고 틀이 비슷합니다. 긴 문서나 여러 상황이 섞인 글은 확인하지 못했습니다.
- Claude Code·Codex를 따로 실행해 스킬이 자동으로 켜지는지 잰 결과가 아닙니다.
- 원문이 모호하거나 근거가 없는 부분, 코드 블록 안의 어색한 주석은 그대로 남았습니다.

## 보존 검사 도구

고치기 전후의 코드, URL, 경로, 숫자 등이 같은지 비교합니다. Python 3이 필요하고 추가 설치는 없습니다. `maltu` 폴더 안에서 실행합니다.

```bash
python3 scripts/check_preserve.py examples/readme-before.md examples/readme-after.md
```

같으면 `통과`, 다르면 `실패`와 달라진 부분을 보여 줍니다. 뜻이 바뀌었는지까지는 잡지 못하므로 결과를 직접 읽어 보세요. 코드: [check_preserve.py](scripts/check_preserve.py)

## 자주 묻는 질문

**AI 탐지기를 통과하게 해 주나요?**
아니요. 읽기 좋게 고치는 도구이고, 탐지기 결과는 시험하지 않았습니다.

**맞춤법 검사기로 써도 되나요?**
권하지 않습니다. 맞춤법과 띄어쓰기를 빠짐없이 확인하려면 전용 검사기를 쓰세요.

**제 말투가 바뀌지 않을까요?**
원래 말투를 지키는 것이 원칙입니다. 원하는 말투가 있으면 "해요체로", "개조식으로"처럼 말해 주세요.

**고친 결과에 대괄호 빈칸이 있어요.**
원문에 없는 정보가 필요한 자리입니다. 직접 채우거나 그 문장을 지우세요.

**13개 상황을 한꺼번에 읽나요?**
아니요. `SKILL.md`를 읽고, 해당하는 상황 파일 하나만 더 읽습니다.

**회사 기밀 문서를 넣어도 되나요?**
스킬 자체는 지침 문서와 로컬에서 도는 검사 스크립트입니다. 다만 글은 사용하는 AI 서비스(Claude, Codex)에 전달되므로 그 서비스의 정책과 회사 규정을 확인하세요.

**Windows에서도 설치할 수 있나요?**
위 명령은 macOS·Linux 셸 기준입니다. Windows에서는 확인하지 않았습니다.

## 기여 방법

어색하게 고친 사례가 가장 도움이 됩니다. 이슈에 다음을 적어 주세요. 개인정보와 회사 비밀은 지우고 올려 주세요.

- 원문
- 받은 결과
- 기대한 결과
- 어떤 상황의 글인지, Claude Code와 Codex 중 무엇을 썼는지

Pull Request를 보낼 때는 이렇게 해 주세요.

- 규칙은 해당 `situations/` 파일에 고치기 전·후 예문과 함께 넣습니다.
- 예문은 직접 쓴 것을 넣습니다. 다른 자료의 문장은 라이선스를 확인하기 전에는 옮기지 않습니다.
- 단어 하나를 무조건 바꾸는 규칙보다, 언제 바꾸지 않는지까지 적은 규칙을 받습니다.

## 라이선스·출처

[MIT 라이선스](LICENSE)입니다. 규칙과 예문은 이 프로젝트에서 새로 썼고, 발상을 참고한 공개 스킬과 글쓰기 가이드는 [NOTICE](NOTICE)에 적었습니다.

## English summary

**maltu** is an agent skill for Claude Code and Codex that rewrites Korean text that sounds AI-generated or translated (translationese) into natural Korean suited to its context. It is a Korean humanizer for writing quality, not an AI detector or a detector-evasion tool.

- **13 contexts:** developer docs, business email, customer support, social and messenger posts, blogs, reports and proposals, notices, résumés and cover letters, presentations, academic writing, press releases, marketing copy, meeting notes and work chat.
- **Guardrails:** keeps numbers, conditions, code, URLs and the original speech level; does not invent facts; leaves `[placeholders]` where information is missing.
- **Install:** clone this repository, then copy the `maltu` folder to `~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex). See the commands above.
- **Testing:** on 60 synthetic samples, 60/60 passed the preservation check; on 30 developer-doc samples, 30/30. The same AI edited and reviewed them, and no real user documents have been tested yet.
- **License:** MIT.
