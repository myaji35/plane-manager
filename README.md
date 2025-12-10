# 📋 Plane Manager - 범용 Plane 프로젝트 관리 도구

다양한 프로젝트에서 재사용 가능한 Plane API 관리 유틸리티입니다.
Story별로 카드화하여 오전/오후 자동 업데이트를 지원합니다.

## 🚀 주요 기능

- ✅ 이슈 상태 자동 업데이트 (Backlog → In Progress → Done)
- 📊 프로젝트 상태 리포트 생성
- 🤖 오전/오후 자동 업데이트
- 💬 이슈 코멘트 자동 추가
- 🔄 패턴 기반 이슈 분류

## 📦 설치 방법

### 1. 폴더 복사

```bash
# plane-manager 폴더를 원하는 프로젝트로 복사
cp -r plane-manager /path/to/your/project/

# 또는 Git 서브모듈로 추가
git submodule add https://github.com/yourusername/plane-manager.git
```

### 2. 설정 파일 생성

```bash
cd plane-manager
cp plane_config_template.json plane_config.json
```

### 3. 설정 파일 편집

`plane_config.json` 파일을 열어 프로젝트 정보를 입력:

```json
{
  "plane_url": "http://34.158.192.195",  // Plane 서버 URL
  "api_token": "plane_api_xxx",          // API 토큰
  "workspace": "testgraph",               // 워크스페이스 슬러그
  "project_id": "xxx-xxx-xxx",           // 프로젝트 ID

  "status_patterns": {
    "done": ["[완료]", "[Done]"],        // Done 상태로 이동할 패턴
    "in progress": ["[진행중]", "[WIP]"], // In Progress로 이동할 패턴
    "backlog": ["[예정]", "[TODO]"]      // Backlog으로 이동할 패턴
  }
}
```

## 🔧 사용 방법

### 기본 명령어

```bash
# 프로젝트 상태 확인
python3 plane_manager.py status

# 상태 리포트 생성
python3 plane_manager.py report

# 이슈 상태 업데이트
python3 plane_manager.py update

# 새 이슈 생성
python3 plane_manager.py create
```

### 자동 업데이트 실행

```bash
# 즉시 한 번 실행 (테스트)
python3 auto_update.py --once

# 스케줄러 실행 (오전 9시, 오후 6시 자동 업데이트)
python3 auto_update.py
```

### 백그라운드 실행 (서버용)

```bash
# nohup으로 백그라운드 실행
nohup python3 auto_update.py > plane_update.log 2>&1 &

# 또는 systemd 서비스로 등록
sudo cp plane-updater.service /etc/systemd/system/
sudo systemctl enable plane-updater
sudo systemctl start plane-updater
```

## 📝 Python 코드에서 사용

```python
from plane_manager import PlaneManager

# 초기화
manager = PlaneManager("plane_config.json")

# 모든 이슈 조회
issues = manager.get_all_issues()

# 이슈 생성
issue_id = manager.create_issue({
    "name": "[Story] 새로운 기능",
    "description_html": "<p>설명</p>",
    "priority": "high"
})

# 이슈 상태 업데이트
manager.update_issue(issue_id, {"state": "in_progress_state_id"})

# 코멘트 추가
manager.add_comment(issue_id, "작업 시작했습니다!")

# 패턴으로 일괄 업데이트
patterns = {
    "done": ["[완료]", "[Done]"],
    "in progress": ["[진행중]"]
}
manager.update_issues_by_pattern(patterns)

# 상태 리포트 생성
report = manager.generate_status_report()
print(report)
```

## 🔍 API 토큰 발급 방법

1. Plane에 로그인
2. 프로필 → Settings → API Tokens
3. "Generate New Token" 클릭
4. 토큰 이름 입력 후 생성
5. 생성된 토큰을 `plane_config.json`에 입력

## 📊 상태 관리 전략

### Story 분류 기준

```
Done (완료됨):
- 구현 완료된 Story
- 테스트 통과
- 문서화 완료

In Progress (진행중):
- 현재 작업중인 Story
- 코드 리뷰 중
- 테스트 진행중

Backlog (대기중):
- 아직 시작하지 않은 Story
- 계획 단계
- 우선순위 대기
```

## 🤝 다른 프로젝트에서 사용하기

### 1. 독립 패키지로 설치

```bash
# pip 패키지로 설치 (PyPI 업로드 후)
pip install plane-manager

# 또는 GitHub에서 직접 설치
pip install git+https://github.com/yourusername/plane-manager.git
```

### 2. 프로젝트별 설정

각 프로젝트 루트에 `plane_config.json` 생성:

```bash
# 프로젝트 A
/project-a/
  └── plane_config.json  # 프로젝트 A 설정

# 프로젝트 B
/project-b/
  └── plane_config.json  # 프로젝트 B 설정
```

### 3. 글로벌 설치

```bash
# 스크립트를 PATH에 추가
sudo ln -s /path/to/plane_manager.py /usr/local/bin/plane-manager
sudo chmod +x /usr/local/bin/plane-manager

# 이제 어디서나 사용 가능
plane-manager status
plane-manager report
```

## 🔒 보안 주의사항

- `plane_config.json` 파일을 Git에 커밋하지 마세요
- `.gitignore`에 추가: `plane_config.json`
- API 토큰은 환경변수로 관리 권장:
  ```bash
  export PLANE_API_TOKEN="your_token"
  ```

## 🚨 문제 해결

### API 토큰 오류
- 토큰이 올바른지 확인
- 토큰 권한 확인 (프로젝트 접근 권한)

### 상태 업데이트 안됨
- Plane 프로젝트에 해당 상태가 있는지 확인
- 상태 이름이 정확히 일치하는지 확인 (대소문자 구분)

### 스케줄러 실행 안됨
- Python schedule 모듈 설치: `pip install schedule`
- 시스템 시간대 확인

## 📱 Slack/Discord 알림 연동

`plane_config.json`에 webhook URL 추가:

```json
{
  "notification": {
    "enabled": true,
    "webhook_url": "https://hooks.slack.com/services/xxx"
  }
}
```

## 🔄 업데이트 내역

- v1.0.0: 초기 버전
  - 이슈 CRUD 기능
  - 상태 자동 업데이트
  - 오전/오후 스케줄러
  - 리포트 생성

## 📄 라이선스

MIT License - 자유롭게 사용하세요!

## 🙋‍♂️ 문의사항

문제가 있거나 기능 제안이 있으면 이슈를 생성해주세요.