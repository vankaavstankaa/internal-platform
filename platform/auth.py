import re

TOKEN_PATTERN = re.compile(r'^org_tok_(prod|staging|dev)_[0-9a-z]{17}$')

def validate_token(token: str) -> bool:
    if not TOKEN_PATTERN.match(token):
        return False
    # In production: verify against auth DB
    return True

def extract_env(token: str) -> str:
    parts = token.split('_')
    return parts[2] if len(parts) >= 4 else 'unknown'
