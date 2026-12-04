"""日志 / 错误信息脱敏：URL 查询串里的密钥、以及已保存的密钥原文，一律替换成 ***。"""
import re

_PARAM = re.compile(r"(?i)\b(app[_-]?secret|secret|password|passwd|pwd|token|access[_-]?token|sign|signature|msgdigest|checkword|key)=([^&\s'\")]+)")
_JSON = re.compile(r'(?i)("(?:app[_-]?secret|secret|password|passwd|pwd|token|access[_-]?token|api[_-]?key|sign|signature)"\s*:\s*")([^"]*)"')
_BEARER = re.compile(r"(?i)(\bBearer\s+)([A-Za-z0-9._\-+=/]+)")
_ENVKEY = re.compile(r"(?i)\b([A-Z][A-Z0-9_]*API[_-]?KEY|[A-Z][A-Z0-9_]*(?:_SECRET|_TOKEN|_PASSWORD))\s*=\s*([^\s&]+)")


def redact(text, secrets=()):
    s = str(text)
    s = _PARAM.sub(lambda m: f"{m.group(1)}=***", s)
    s = _JSON.sub(lambda m: f'{m.group(1)}***"', s)
    s = _BEARER.sub(lambda m: f"{m.group(1)}***", s)
    s = _ENVKEY.sub(lambda m: f"{m.group(1)}=***", s)
    for v in secrets:
        if v and isinstance(v, str) and len(v) >= 4:
            s = s.replace(v, "***")
    return s
