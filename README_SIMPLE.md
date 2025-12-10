# 🚀 Plane Manager - 즉시 사용 가능!

**같은 Plane 워크스페이스(testgraph)의 모든 프로젝트에서 바로 사용 가능합니다.**
토큰이 이미 저장되어 있어 별도 설정이 필요 없습니다.

## ⚡ 10초 시작 가이드

```bash
# 1. 클론
git clone https://github.com/myaji35/plane-manager.git
cd plane-manager

# 2. 바로 사용!
./plane insuregraph status   # InsureGraph 프로젝트 상태
./plane insuregraph update   # 상태 자동 업데이트
```

## 📋 지원 프로젝트 (testgraph 워크스페이스)

| 프로젝트명 | 명령어 | 설명 |
|------------|--------|------|
| insuregraph | `./plane insuregraph` | InsureGraph Pro |
| test | `./plane test` | 테스트 프로젝트 |
| demo | `./plane demo` | 데모 프로젝트 |

## 🔧 새 프로젝트 추가

같은 워크스페이스의 새 프로젝트 추가:

1. Plane에서 프로젝트 ID 확인 (UUID 형식)
2. `config/default.json` 편집:
```json
"projects": {
  "insuregraph": "a53c6c7c-7e21-4e59-a870-b4a12f6a54f1",
  "myproject": "your-project-uuid"  // 추가
}
```
3. 사용: `./plane myproject status`

## 🎯 명령어

```bash
./plane [프로젝트] status   # 이슈 목록
./plane [프로젝트] report   # 상태 리포트
./plane [프로젝트] update   # 상태 업데이트
./plane [프로젝트] list     # 전체 이슈 상세
```

## 🔑 토큰 정보

- **워크스페이스**: testgraph
- **Plane URL**: http://34.158.192.195
- **토큰**: 이미 저장됨 (config/default.json)
- **권한**: 워크스페이스 내 모든 프로젝트 접근 가능

## 💡 다른 워크스페이스에서 사용하려면?

Fork 후 `config/default.json` 수정:
```json
{
  "plane_url": "your-plane-url",
  "api_token": "your-token",
  "workspace": "your-workspace"
}
```

---
**testgraph 워크스페이스 전용** - 토큰 설정 없이 바로 사용!