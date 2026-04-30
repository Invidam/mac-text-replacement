# mac-text-replacement

JSON 데이터를 [Espanso](https://espanso.org) 텍스트 확장 설정(YAML)으로 변환하는 도구.

macOS 기본 텍스트 대치는 터미널에서 작동하지 않지만, Espanso는 터미널을 포함한 모든 앱에서 동작합니다.

## 설치 및 초기 설정

### 1. Espanso 설치

```bash
brew install espanso
```

### 2. 접근성 권한 허용

Espanso가 키 입력을 감지하려면 macOS 접근성 권한이 필요합니다.

```bash
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"
```

열린 설정 화면에서 **Espanso** 토글을 켜세요.

### 3. Espanso 실행

```bash
espanso service register   # macOS 로그인 시 자동 시작
open /Applications/Espanso.app
```

> `espanso start`가 `launchctl` 에러를 낼 경우, `open /Applications/Espanso.app`으로 직접 실행하세요.

상태 확인:

```bash
espanso status   # "espanso is running" 출력되면 정상
```

### 4. 동작 확인

아무 앱(터미널 포함)에서 `:espanso`를 타이핑해서 `Hi there!`로 변환되면 정상입니다.

## 사용법

### 1. 입력 JSON 준비

`name`이 trigger(입력), `id`가 replace(변환 결과)입니다.

```json
[
  {"name": ":mkt", "id": "마케팅팀"},
  {"name": ":dev", "id": "개발팀"},
  {"name": ":email", "id": "contact@example.com"},
  {"name": ":lgtm", "id": "Looks good to me"}
]
```

> **주의:** Espanso는 한글 조합 입력을 매칭하지 못하므로, trigger(name)는 반드시 **영어**로 작성해야 합니다. 변환 결과(id)는 한글/영어 모두 가능합니다.

### 2. Espanso YAML로 변환

```bash
python3 convert_to_espanso.py sample.json output.yml
```

`--prefix` 옵션으로 trigger 앞에 접두사를 붙일 수 있습니다:

```bash
python3 convert_to_espanso.py sample.json output.yml --prefix :
```

> trigger에 `:` 같은 접두사를 붙이면 일반 입력과 혼동을 방지할 수 있습니다.

### 3. Espanso에 적용

생성된 YAML 파일을 Espanso 설정 폴더에 복사합니다:

```bash
cp output.yml "$(espanso path config)/match/output.yml"
```

Espanso는 파일 변경을 자동 감지하므로 재시작 없이 바로 적용됩니다.
자동 감지가 안 될 경우 수동 재시작:

```bash
# 방법 1: CLI
espanso restart

# 방법 1이 안 될 경우: 앱 재실행
pkill -f Espanso && sleep 2 && open /Applications/Espanso.app
```

### 4. 사용

아무 앱(터미널 포함)에서 trigger를 타이핑하면 자동 변환됩니다.

| 타입 | 입력 | 변환 결과 |
|------|------|-----------|
| 영→한 | `:mkt` | 마케팅팀 |
| 영→한 | `:dev` | 개발팀 |
| 영→한 | `:thx` | 감사합니다 |
| 영→한 | `:addr` | 서울특별시 강남구 테헤란로 123 |
| 영→영 | `:email` | contact@example.com |
| 영→영 | `:lgtm` | Looks good to me |
| 영→영 | `:wip` | Work in progress |

### 5. 데이터 추가/수정

1. JSON 파일 수정
2. 다시 변환 & 복사:

```bash
python3 convert_to_espanso.py sample.json output.yml
cp output.yml "$(espanso path config)/match/output.yml"
```

## 옵션

| 옵션 | 설명 | 기본값 |
|------|------|--------|
| `--prefix` | trigger 앞에 붙일 접두사 (예: `:`, `/`) | (없음) |

## 주의사항

- **한글 trigger 미지원**: Espanso가 한글 조합 입력을 감지하지 못합니다. trigger는 영어로 작성하세요.
- **중복 검증**: trigger가 중복되면 변환이 중단됩니다.
- **설정 폴더 위치**: `espanso path config` (기본: `~/Library/Application Support/espanso/`)
- **매치 파일 위치**: `~/Library/Application Support/espanso/match/`

## 파일 구조

```
mac-text-replacement/
├── convert_to_espanso.py   # JSON → Espanso YAML 변환 스크립트
├── sample.json             # 샘플 입력 데이터
└── README.md
```
