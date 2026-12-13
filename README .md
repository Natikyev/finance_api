# Finance API

A small REST API built with FastAPI and SQLite that stores income and expense records.

## Setup and run

```
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs, click **Authorize** and enter the token.

## Token

Every request needs the `X-Token` header. The default token is `secret-token-123`.
It can be changed with the `API_TOKEN` environment variable.

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| POST | /records | Add a record |
| GET | /records | List all records |
| GET | /records/{id} | Get one record |
| DELETE | /records/{id} | Delete one record |

## Questions

### 1. Why did you choose middleware or a dependency for token authentication? What is one advantage?

token olmasa 401 xetasi verir

### 2. Why are parameterized queries safer than f-strings? Give a harmful input example.

f-string ilə istifadəçinin mətni SQL koduna qarışır, ona görə zərərli mətn sorğunu dəyişə bilər. ? isə mətni yalnız məlumat kimi ötürür. Məsələn, ' OR '1'='1 f-string ilə yazılmış DELETE sorğusunda bütün qeydləri silə bilər.

 ? metni melumat kimi saxlayir hecne silinmir

 ' OR ' 1'='1

### 3. What is the difference between RecordCreate and RecordResponse, and why keep them separate?

RecordCreate istifadəçinin göndərdiyi məlumatdir,RecordResponse	API-nin qaytardığı məlumatdir

### 4. What happens, step by step, when a client sends POST /records? Name each file.

main.py middleware sorgusunu qebul edir,ayth.py tokeni yoxlayir eks halda 401 xetasi verir,schemas.py recordcreate melumatini yoxlayir sehv olarsa 422 xetasi verir,sonda main.py middleware cap edir,men 201 aliram

### 5. What was the hardest bug you hit, and how did you fix it?

POST /records 401 Unauthorized qaytardı, çünki səhifə yeniləndikdən sonra token silinmişdi.Sehifeni yeniledim ve token i daxil etdikden sonra duzeldi
