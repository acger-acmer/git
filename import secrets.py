import secrets
import string

def generate_password(length=16, use_digits=True, use_special=True):
    """
    生成一个安全的随机密码
    """
    # 基础字符集：小写字母
    chars = string.ascii_lowercase
    
    # 根据需求添加字符集
    if use_digits:
        chars += string.digits
    if use_special:
        chars += string.punctuation
    chars += string.ascii_uppercase # 默认加上大写字母

    # 确保密码长度至少能包含各类字符
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits) if use_digits else secrets.choice(chars),
        secrets.choice(string.punctuation) if use_special else secrets.choice(chars)
    ]

    # 填充剩余长度
    password += [secrets.choice(chars) for _ in range(length - len(password))]

    # 打乱顺序以增加随机性
    secrets.SystemRandom().shuffle(password)
    
    return ''.join(password)

# --- 测试运行 ---
new_pass = generate_password(20)
print(f"✨ 为你生成的安全密码是: {new_pass}")