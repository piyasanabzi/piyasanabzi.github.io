# EK sözlüğündeki genişletmeleri ilgili yazıya ekler (yazı sonundaki fiyat kutusundan hemen önce)
# ve yazının güncelleme tarihini yeniler.
EK_TARIH = "2026-12-05"
for _s, _ek in EK.items():
    assert _s in A, _s
    _m = A[_s]
    _i = _m.rfind('<div class="box gold">')
    if _i < 0: _i = _m.rfind('<p class="note">')
    assert _i >= 0, _s
    A[_s] = _m[:_i] + _ek + _m[_i:]
ARTS[:] = [(s, t, d, EK_TARIH if s in EK else dt) for s, t, d, dt in ARTS]
