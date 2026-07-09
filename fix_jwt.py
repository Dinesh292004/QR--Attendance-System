import os
import glob

def fix_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # In auth.py, we need to change create_access_token
    if filepath.endswith('auth.py'):
        content = content.replace(
            'token = create_access_token(identity={"id": user.id, "role": user.role})',
            'token = create_access_token(identity=str(user.id), additional_claims={"id": user.id, "role": user.role})'
        )

    # replace get_jwt_identity() with get_jwt()
    content = content.replace('get_jwt_identity()', 'get_jwt()')
    
    # replace import get_jwt_identity with import get_jwt
    content = content.replace('get_jwt_identity', 'get_jwt')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

for filepath in glob.glob('app/**/*.py', recursive=True):
    fix_file(filepath)

print('Fixed JWT issues')
