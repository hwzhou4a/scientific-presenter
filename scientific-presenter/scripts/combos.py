"""Reference swatches in supplied order and indices for focal, peer and third marks."""
COMBOS = {
    1: ('Sand & slate', 'FBF6E3 FAE9C8 E3BDAA 7B9097', (3,2,1)),
    2: ('Silver & olive', 'C6D0D4 737B7B 383F0F 21220A', (2,1,3)),
    3: ('Rose & indigo', 'C7ACB0 8188AD 594958 272B56', (3,1,2)),
    4: ('Sage & clay', 'E5EDE3 909C87 954738 39422F', (2,3,1)),
    5: ('Apricot & cobalt', 'D2AD98 4B7FCC 225295 041E4F', (2,1,3)),
    6: ('Mist & petrol', 'D5DBDC 86A1B1 295C6C 0D334A', (2,1,3)),
    7: ('Wheat & plum', 'DEC19C 8D8089 59434E 3E495B', (2,1,3)),
    8: ('Blush & ink', 'DFC7BA 9298C6 37507E 161C2E', (2,1,3)),
    9: ('Sea glass', 'B3C3B5 81B2AA 579186 174E42', (3,2,1)),
}

def resolve(combo):
    """Accept a reference ID or a custom fill, peer, focal and optional third."""
    import re
    if type(combo) is int and combo in COMBOS:
        return COMBOS[combo]
    if isinstance(combo,str):
        if combo in {str(i) for i in COMBOS}:
            return COMBOS[int(combo)]
        parts = [x.strip().upper() for x in combo.split(',')]
        if len(parts) in (3,4) and all(re.fullmatch('#?[0-9A-F]{6}',x) for x in parts):
            raw = [x.lstrip('#') for x in parts]
            if len(set(raw)) != len(raw):
                raise ValueError('Use distinct swatches')
            return 'Custom', ' '.join(raw), (2,1,3) if len(raw)==4 else (2,1)
    raise ValueError('Use a reference ID or comma-separated hex values for fill, peer, focal and optional third')
