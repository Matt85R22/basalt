import sys, json
sys.path.insert(0, r'H:\basalt')
from serve.config import engine_flags_of, check_engine_flags

known = engine_flags_of(r'H:\basalt\bin\basalt.exe')
print(f'flag conosciuti dal binario: {len(known)}')
for name in ['basalt_config_q4K_XL-256K-CTX.json', 'basalt_config_q4K_XL-256K-CTX-v2.json',
             'basalt_config_q4K_XL-256K-CTX-v3-resident.json',
             'basalt_config_q4K_XL-8K-CTX.json', 'basalt_config_q2.json']:
    p = r'H:\basalt' + '\\' + name
    cfg = json.load(open(p, encoding='utf-8'))
    words = []
    for k, v in cfg.get('engine', {}).items():
        vs = v if isinstance(v, list) else [v]
        words += ['--' + k] + [str(x) for x in vs]
    try:
        check_engine_flags(words, known, name)
        print(name + ': FLAGS OK -> ' + ', '.join(sorted(cfg['engine'])))
    except ValueError as e:
        print(name + ': BOCCIATA -> ' + str(e))
