/* 국내 서비스 준비 중 안내 (2026-12-05 적용, 2026-12-07 문구 통일)
 * - 모든 /ko/ 페이지: 하단 고정 안내 바 (닫기 가능, 닫으면 이 브라우저에서 7일간 숨김)
 * - signup.html: 신규 가입 중단 안내 화면으로 덮음 (기존 회원 로그인은 그대로 가능)
 * - 내부 사정은 쓰지 않고 "국내 서비스 오픈 준비 중"으로만 안내한다.
 */
(function () {
  var HUB = 'https://vingly.kr/'
  var KEY = 'vingly_ko_notice_closed_at'
  var isSignup = /\/signup(\.html)?$/.test(location.pathname)

  var LIFT_ID = 'vingly-ko-notice-lift'

  function css(el, s) { el.setAttribute('style', s); return el }

  /* 안내 바가 화면 아래를 차지하므로, 페이지 자체의 하단 고정 바(스크롤 CTA·모바일 구매바)를
     안내 바 위로 올려 서로 겹치지 않게 한다. */
  function liftFixedBars(h) {
    var st = document.getElementById(LIFT_ID)
    if (!st) {
      st = document.createElement('style')
      st.id = LIFT_ID
      ;(document.head || document.documentElement).appendChild(st)
    }
    st.textContent = '.sticky-cta,.mobile-buy.ready{bottom:' + h + 'px !important}'
  }

  function clearLift() {
    var st = document.getElementById(LIFT_ID)
    if (st && st.parentNode) st.parentNode.removeChild(st)
  }

  function closedRecently() {
    try {
      var t = parseInt(localStorage.getItem(KEY) || '0', 10)
      return t && (Date.now() - t) < 7 * 24 * 60 * 60 * 1000
    } catch (e) { return false }
  }

  function bar() {
    if (closedRecently()) return
    var b = css(document.createElement('div'),
      'position:fixed;left:0;right:0;bottom:0;z-index:2147483000;background:#1F1F1F;color:#fff;' +
      'padding:12px 44px 12px 16px;font:500 13px/1.55 Pretendard,-apple-system,sans-serif;' +
      'text-align:center;box-shadow:0 -2px 12px rgba(0,0,0,.18);word-break:keep-all')
    b.setAttribute('role', 'status')
    b.innerHTML =
      '국내 서비스는 <b>오픈 준비 중</b>입니다. ' +
      '현재 빙글리는 해외 크리에이터 매칭 허브(vingly.kr)를 운영 중입니다. ' +
      '<a href="' + HUB + '" style="color:#FFD54F;font-weight:700;text-decoration:underline">vingly.kr 보기</a>'
    var x = css(document.createElement('button'),
      'position:absolute;right:10px;top:50%;transform:translateY(-50%);background:none;border:0;' +
      'color:#fff;font-size:20px;line-height:1;cursor:pointer;padding:6px')
    x.setAttribute('aria-label', '안내 닫기')
    x.textContent = '×'
    x.onclick = function () {
      try { localStorage.setItem(KEY, String(Date.now())) } catch (e) {}
      b.remove(); clearLift()
      document.body.style.paddingBottom = ''
      window.removeEventListener('resize', sync)
    }
    b.appendChild(x)
    document.body.appendChild(b)

    var h = b.offsetHeight
    document.body.style.paddingBottom = (h + 8) + 'px'
    liftFixedBars(h)

    function sync() {
      var nh = b.offsetHeight
      if (nh !== h) {
        h = nh
        document.body.style.paddingBottom = (h + 8) + 'px'
        liftFixedBars(h)
      }
    }
    window.addEventListener('resize', sync)
  }

  function signupGate() {
    var o = css(document.createElement('div'),
      'position:fixed;inset:0;z-index:2147483001;background:rgba(250,249,246,.97);' +
      'display:flex;align-items:center;justify-content:center;padding:24px')
    o.innerHTML =
      '<div style="max-width:420px;width:100%;background:#fff;border:1px solid #D6D3CC;border-radius:16px;' +
      'padding:28px 24px;text-align:center;font:400 14px/1.65 Pretendard,-apple-system,sans-serif;color:#1F1F1F;word-break:keep-all">' +
      '<div style="font:700 18px/1.4 Pretendard,sans-serif;margin-bottom:10px">국내 신규 가입은 오픈 준비 중입니다</div>' +
      '<p style="margin:0 0 18px;color:#5F5F5F">국내 서비스는 오픈 준비 중입니다. ' +
      '이미 가입하신 분은 로그인해서 계정을 그대로 이용하실 수 있습니다.</p>' +
      '<a href="/ko/login.html" style="display:block;padding:12px;border-radius:10px;background:#1F1F1F;color:#fff;text-decoration:none;font-weight:700;margin-bottom:8px">기존 회원 로그인</a>' +
      '<a href="' + HUB + '" style="display:block;padding:12px;border-radius:10px;border:1px solid #D6D3CC;color:#1F1F1F;text-decoration:none;font-weight:600">해외 크리에이터 허브 보기</a>' +
      '<p style="margin:16px 0 0;font-size:12px;color:#6A6A6A">문의: vingly.official@gmail.com</p></div>'
    document.body.appendChild(o)
    document.body.style.overflow = 'hidden'
  }

  function run() { if (isSignup) signupGate(); else bar() }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run)
  else run()
})()
