# 🚀 Plane Manager 설치 및 적용 가이드

## 📋 목차
1. [빠른 시작](#빠른-시작)
2. [프로젝트별 설정](#프로젝트별-설정)
3. [다양한 설치 방법](#다양한-설치-방법)
4. [실제 적용 예제](#실제-적용-예제)

---

## 🎯 빠른 시작

### 1단계: 도구 다운로드
```bash
# GitHub에서 직접 다운로드
git clone https://github.com/yourusername/plane-manager.git
cd plane-manager
```

### 2단계: Plane API 토큰 발급
1. Plane 로그인 → Profile → Settings → API Tokens
2. "Generate New Token" 클릭
3. 토큰 복사

### 3단계: 설정 파일 생성
```bash
cp plane_config_template.json plane_config.json
nano plane_config.json  # 또는 원하는 에디터
```

### 4단계: 설정 파일 수정
```json
{
  "plane_url": "https://your-plane-instance.com",
  "api_token": "plane_api_your_token_here",
  "workspace": "your-workspace-slug",
  "project_id": "your-project-uuid"
}
```

---

## 🔧 프로젝트별 설정

### A. 웹 개발 프로젝트
```json
{
  "plane_url": "http://plane.company.com",
  "api_token": "plane_api_xxx",
  "workspace": "web-team",
  "project_id": "web-project-id",

  "status_patterns": {
    "done": ["[완료]", "[Deployed]", "[Merged]"],
    "in progress": ["[개발중]", "[PR Open]", "[Testing]"],
    "backlog": ["[계획]", "[Design]", "[Blocked]"]
  }
}
```

### B. 모바일 앱 프로젝트
```json
{
  "plane_url": "http://plane.company.com",
  "api_token": "plane_api_xxx",
  "workspace": "mobile-team",
  "project_id": "app-project-id",

  "status_patterns": {
    "done": ["[Released]", "[v", "[Tested]"],
    "in progress": ["[Dev]", "[QA]", "[Review]"],
    "backlog": ["[Feature]", "[Bug]", "[Enhancement]"]
  }
}
```

### C. DevOps/인프라 프로젝트
```json
{
  "plane_url": "http://plane.company.com",
  "api_token": "plane_api_xxx",
  "workspace": "devops",
  "project_id": "infra-project-id",

  "status_patterns": {
    "done": ["[Deployed]", "[Automated]", "[Resolved]"],
    "in progress": ["[Implementing]", "[Testing]", "[Monitoring]"],
    "backlog": ["[Planning]", "[Research]", "[Pending]"]
  }
}
```

---

## 📦 다양한 설치 방법

### 방법 1: 로컬 복사 (가장 간단)
```bash
# 1. 폴더 복사
cp -r /path/to/plane-manager ~/my-project/

# 2. 설정
cd ~/my-project/plane-manager
cp plane_config_template.json plane_config.json
# plane_config.json 편집

# 3. 사용
python3 plane_manager.py status
```

### 방법 2: pip 패키지 설치
```bash
# 1. 패키지 설치
pip install git+https://github.com/yourusername/plane-manager.git

# 2. 프로젝트에 설정 파일 생성
cd ~/my-project
curl -O https://raw.githubusercontent.com/yourusername/plane-manager/main/plane_config_template.json
mv plane_config_template.json plane_config.json
# plane_config.json 편집

# 3. 어디서나 사용
plane-manager status
plane-manager report
plane-update --once
```

### 방법 3: Docker 컨테이너
```dockerfile
# Dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY plane-manager/ /app/
RUN pip install schedule
CMD ["python3", "auto_update.py"]
```

```bash
# 빌드 및 실행
docker build -t plane-manager .
docker run -d -v $(pwd)/plane_config.json:/app/plane_config.json plane-manager
```

### 방법 4: systemd 서비스 (Linux 서버)
```ini
# /etc/systemd/system/plane-updater.service
[Unit]
Description=Plane Project Auto Updater
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/plane-manager
ExecStart=/usr/bin/python3 /home/ubuntu/plane-manager/auto_update.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

```bash
# 서비스 활성화
sudo systemctl enable plane-updater
sudo systemctl start plane-updater
sudo systemctl status plane-updater
```

### 방법 5: cron 작업 (간단한 스케줄링)
```bash
# crontab -e
# 오전 9시 업데이트
0 9 * * * cd /path/to/plane-manager && python3 auto_update.py --once

# 오후 6시 업데이트
0 18 * * * cd /path/to/plane-manager && python3 auto_update.py --once
```

---

## 🎨 실제 적용 예제

### 예제 1: React 프로젝트
```bash
cd ~/projects/my-react-app
git clone https://github.com/plane-manager/plane-manager.git .plane
cd .plane
cp plane_config_template.json plane_config.json
```

```json
// plane_config.json
{
  "plane_url": "http://plane.mycompany.com",
  "api_token": "plane_api_react_token",
  "workspace": "frontend",
  "project_id": "react-app-uuid",

  "status_patterns": {
    "done": ["[Component]", "[Hook]", "[Test]"],
    "in progress": ["[UI]", "[State]", "[API]"],
    "backlog": ["[Feature]", "[Refactor]", "[Optimize]"]
  }
}
```

### 예제 2: Python Django 프로젝트
```bash
cd ~/projects/django-backend
mkdir scripts
cd scripts
git clone https://github.com/plane-manager/plane-manager.git
```

```python
# manage_plane.py
import sys
sys.path.append('./plane-manager')
from plane_manager import PlaneManager

manager = PlaneManager('./plane-manager/plane_config.json')
report = manager.generate_status_report()
print(report)
```

### 예제 3: 멀티 프로젝트 관리
```bash
# 중앙 관리 폴더 생성
mkdir ~/plane-central
cd ~/plane-central

# 각 프로젝트별 설정
mkdir configs
echo '{}' > configs/project-a.json
echo '{}' > configs/project-b.json
echo '{}' > configs/project-c.json

# 통합 스크립트
cat > update_all.sh << 'EOF'
#!/bin/bash
for config in configs/*.json; do
    project=$(basename $config .json)
    echo "Updating $project..."
    python3 plane_manager.py update --config $config
done
EOF

chmod +x update_all.sh
./update_all.sh
```

---

## 🔄 CI/CD 통합

### GitHub Actions
```yaml
# .github/workflows/plane-update.yml
name: Update Plane Status

on:
  push:
    branches: [main]
  schedule:
    - cron: '0 9,18 * * *'  # 오전 9시, 오후 6시

jobs:
  update:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'

      - name: Update Plane Issues
        env:
          PLANE_API_TOKEN: ${{ secrets.PLANE_API_TOKEN }}
        run: |
          cd plane-manager
          python3 auto_update.py --once
```

### GitLab CI
```yaml
# .gitlab-ci.yml
plane-update:
  stage: deploy
  script:
    - cd plane-manager
    - python3 auto_update.py --once
  only:
    - schedules
```

---

## 🛠 문제 해결

### 권한 문제
```bash
chmod +x plane_manager.py auto_update.py
```

### 의존성 문제
```bash
# Python 3 확인
python3 --version

# schedule 모듈 설치 (선택)
pip3 install --user schedule
```

### API 토큰 보안
```bash
# 환경 변수 사용
export PLANE_API_TOKEN="your_token"

# .env 파일 사용
echo "PLANE_API_TOKEN=your_token" > .env
```

---

## 💡 팁과 트릭

### 1. 별칭(Alias) 설정
```bash
# ~/.bashrc 또는 ~/.zshrc
alias plane-status='python3 ~/plane-manager/plane_manager.py status'
alias plane-report='python3 ~/plane-manager/plane_manager.py report'
alias plane-update='python3 ~/plane-manager/auto_update.py --once'
```

### 2. 여러 프로젝트 관리
```bash
# 프로젝트별 별칭
alias plane-web='python3 ~/plane-manager/plane_manager.py --config ~/configs/web.json'
alias plane-app='python3 ~/plane-manager/plane_manager.py --config ~/configs/app.json'
```

### 3. Slack 알림 연동
```json
{
  "notification": {
    "enabled": true,
    "webhook_url": "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"
  }
}
```

---

## 📞 지원

문제가 있으면:
1. README.md 확인
2. 설정 파일 검증
3. API 토큰 확인
4. Plane 서버 상태 확인

이 가이드를 따라하면 어떤 프로젝트에도 Plane Manager를 쉽게 적용할 수 있습니다!