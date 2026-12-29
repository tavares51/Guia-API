# Guia API · Local business directory platform (Django REST)

> **Portfolio case** by [Victor Tavares](https://github.com/tavares51) · Backend developer (Python & .NET) · Available for freelance and remote contracts
> 🇧🇷 [Resumo em português](#-resumo-em-português)

Backend of a city guide: a directory where local businesses publish their profile, photos and social links on paid plans, alongside classifieds, news posts and advertising banners. It serves a Next.js front end and an admin panel for the editorial team, and was deployed on AWS (Elastic Beanstalk, RDS PostgreSQL and S3).

---

## Domain

| App | Responsibility |
| --- | --- |
| `commerce` | Businesses, business types, subscription plans, photos and social media links |
| `classified` | Classified ads |
| `post` | News and editorial posts with images (rich text editor) |
| `advertising` | Advertising banners |
| `address` | Addresses shared across entities |
| `guia_services` | Directory services |
| `contact` | Contact form endpoint |

## Architecture

```mermaid
flowchart LR
    FE[Next.js front end] --> API[Django REST Framework]
    ADM[Editorial team] --> DA[Django Admin<br/>+ CKEditor]
    API --> DB[(PostgreSQL · AWS RDS)]
    DA --> DB
    API --> S3[(AWS S3<br/>media & static)]
    API -.deployed on.-> EB[AWS Elastic Beanstalk]
```

## Tech stack

Python · Django 3.2 · Django REST Framework · django-filter · PostgreSQL · AWS (Elastic Beanstalk, RDS, S3 via django-storages / boto3) · CKEditor

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export DJANGO_SECRET_KEY=change-me DB_NAME=bd_dev DB_USER=postgres DB_PASSWORD=postgres DB_HOST=localhost
# for S3 media: AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_STORAGE_BUCKET_NAME
python manage.py migrate
python manage.py runserver
```

All credentials are read from environment variables.

## What this case demonstrates

- Modeling a **multi-module content and directory platform** with Django apps per domain.
- A **REST API for a headless front end** plus an admin panel for non-technical editors.
- **Cloud deployment on AWS** with managed database and object storage.

---

## 🇧🇷 Resumo em português

Backend de um **guia da cidade**: comércios locais publicam perfil, fotos e redes sociais em planos pagos, com classificados, notícias e banners de publicidade. API em **Django REST Framework** para um front-end Next.js e painel administrativo para a equipe editorial, com deploy na AWS (Elastic Beanstalk, RDS e S3).

---

## Work with me · Trabalhe comigo

I build backends, integrations and AI-powered tools for companies in Brazil and abroad.

📧 [vhstavares@gmail.com](mailto:vhstavares@gmail.com) · 💼 [LinkedIn](https://www.linkedin.com/in/victor-hugo-soares-tavares-642255160/) · 🌐 [V2 Aliança](https://v2alianca.com.br/quem-somos)
