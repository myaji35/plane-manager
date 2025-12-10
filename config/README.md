# 📋 Config 디렉토리 설명

## 🔑 default.json
**testgraph 워크스페이스 전용 설정 파일**

### 포함 정보
- **Plane URL**: http://34.158.192.195
- **API Token**: plane_api_b3f5a2722d364436a58141d501e277c0
- **Workspace**: testgraph
- **프로젝트 매핑**: 프로젝트 이름 → UUID

### 토큰 권한
이 토큰은 testgraph 워크스페이스의 모든 프로젝트에 접근 가능합니다:
- 이슈 조회/생성/수정
- 코멘트 추가
- 상태 변경
- 리포트 생성

### 보안 주의사항
⚠️ **같은 워크스페이스 사용자만 이 저장소를 사용하세요**
- testgraph 워크스페이스 외부에서는 사용 불가
- 다른 워크스페이스는 Fork 후 자체 토큰 사용

### 프로젝트 추가 방법
```json
"projects": {
  "insuregraph": "a53c6c7c-7e21-4e59-a870-b4a12f6a54f1",
  "newproject": "새-프로젝트-UUID"  // 추가
}
```

### 다른 워크스페이스에서 사용
1. 이 저장소를 Fork
2. `config/default.json` 수정:
   - plane_url: 자신의 Plane 서버
   - api_token: 자신의 API 토큰
   - workspace: 자신의 워크스페이스
3. 팀원들과 Fork 저장소 공유

---
**testgraph 팀 전용** - 토큰이 포함되어 있어 바로 사용 가능!