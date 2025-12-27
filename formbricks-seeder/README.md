# Formbricks Seeder

## Setup

1. Clone repo
2. Create virtualenv
3. Copy `.env.example` → `.env`
4. Add Formbricks API key

## Commands

python main.py formbricks up  
python main.py formbricks generate  
python main.py formbricks seed  
python main.py formbricks down  

## Notes

- Uses Management API for users & surveys
- Uses Client API for responses
- No direct DB access
