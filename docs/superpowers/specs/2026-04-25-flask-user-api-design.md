# Flask REST API 서버 - 사용자 관리

## 개요

사용자 관리 기능을 제공하는 Flask REST API 서버. JWT 기반 인증, Swagger UI 자동 문서화 포함.

## 프로젝트 구조

```
day4/
├── app/
│   ├── __init__.py          # create_app() 팩토리
│   ├── config.py            # Dev/Test/Prod 설정
│   ├── extensions.py        # DB, JWT 등 확장 초기화
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py          # User 모델
│   ├── api/
│   │   ├── __init__.py      # Blueprint + API 등록
│   │   ├── auth.py          # 회원가입/로그인/토큰갱신
│   │   └── users.py         # 사용자 CRUD
│   └── utils/
│       └── __init__.py      # 공통 데코레이터, 헬퍼
├── migrations/              # Flask-Migrate (Alembic)
├── tests/
│   ├── conftest.py          # pytest fixtures
│   ├── test_auth.py
│   └── test_users.py
├── requirements.txt
├── .env                     # 환경변수 (gitignore)
├── .gitignore
└── run.py                   # python run.py로 실행
```

## 데이터 모델

### User

| 필드 | 타입 | 제약 | 설명 |
|------|------|------|------|
| id | Integer | PK, auto | 자동 생성 |
| username | String(80) | unique, not null | 사용자명 |
| email | String(120) | unique, not null | 이메일 |
| password_hash | String(255) | not null | bcrypt 해시 |
| created_at | DateTime | default=utcnow | 생성 시각 |
| updated_at | DateTime | on update | 수정 시각 |

## API 엔드포인트

### 인증 (`/api/auth`)

| Method | Path | 설명 | 인증 |
|--------|------|------|------|
| POST | `/api/auth/register` | 회원가입 | 없음 |
| POST | `/api/auth/login` | 로그인 → access/refresh 토큰 발급 | 없음 |
| POST | `/api/auth/refresh` | 토큰 갱신 | refresh token |
| POST | `/api/auth/logout` | 로그아웃 | access token |

### 사용자 (`/api/users`)

| Method | Path | 설명 | 인증 |
|--------|------|------|------|
| GET | `/api/users/` | 사용자 목록 (페이지네이션) | access token |
| GET | `/api/users/<id>` | 사용자 상세 | access token |
| PUT | `/api/users/<id>` | 사용자 수정 | access token (본인만) |
| DELETE | `/api/users/<id>` | 사용자 삭제 | access token (본인만) |

## 기술 스택

### 핵심 의존성

- **Flask** — 웹 프레임워크
- **flask-restx** — REST API + Swagger UI 자동 생성
- **flask-sqlalchemy** — ORM (SQLAlchemy 래퍼)
- **flask-migrate** — DB 마이그레이션 (Alembic)
- **flask-jwt-extended** — JWT 인증
- **werkzeug.security** — 비밀번호 해싱 (pbkdf2)
- **python-dotenv** — .env 환경변수 로드

### 개발 의존성

- **pytest** — 테스트 프레임워크
- **pytest-cov** — 테스트 커버리지

## 설정

- **데이터베이스**: 개발은 SQLite (`instance/app.db`), 운영은 PostgreSQL 가능하도록 config 분기
- **JWT**: access 토큰 만료 15분, refresh 토큰 만료 7일
- **환경변수**: `.env` 파일로 관리
  - `SECRET_KEY` — Flask 세션 서명
  - `DATABASE_URL` — DB 연결 문자열
  - `JWT_SECRET_KEY` — JWT 서명 키

## 에러 처리

- 400: 잘못된 요청 (유효성 검증 실패)
- 401: 인증 실패 (토큰 없음/만료)
- 403: 권한 없음 (다른 사용자 리소스 접근)
- 404: 리소스 없음
- 409: 충돌 (중복 username/email)
- 500: 서버 오류

## 테스트 전략

- pytest + Flask test client 사용
- 테스트용 DB는 인메모리 SQLite 사용
- 각 테스트마다 DB 초기화 (fixture)
- 인증 API와 사용자 CRUD API 분리 테스트
