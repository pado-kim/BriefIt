/* 앱을 새로 연 세션에서 한 번만 보이는 스플래시(로고 애니메이션). 모든 화면의 <head>에서 입구 검사(profile.js) 뒤에 불러온다.
   화면마다 같은 코드를 복사하지 않도록 레이어를 여기서 만들어 넣는다. 스타일은 styles/splash.css, 크기는 tokens.css의 --splash-* 변수.
   점 좌표는 assets/logo/brief-it-symbol-black.svg 그대로다. [x, y, 반지름, 겹 번호] (겹 0이 중앙, 4가 가장 바깥) */
(function () {
  var SHOWN_KEY = 'briefit.splashShown';
  var SVG_NS = 'http://www.w3.org/2000/svg';
  var root = document.documentElement;

  var DOTS = [
    [10, 60, 1.73, 4],
    [16.25, 70.83, 1.73, 4],
    [22.5, 81.65, 1.73, 3],
    [28.75, 92.48, 1.73, 4],
    [35, 103.3, 1.73, 4],
    [16.25, 49.17, 1.73, 4],
    [16.69, 60, 3.31, 4],
    [23.91, 72.5, 3.31, 3],
    [38.35, 97.51, 3.31, 4],
    [47.5, 103.3, 1.73, 4],
    [22.5, 38.35, 1.73, 3],
    [23.91, 47.5, 3.31, 3],
    [28.17, 60, 4.69, 2],
    [36.12, 73.78, 4.69, 2],
    [44.08, 87.57, 4.69, 2],
    [52.78, 97.51, 3.31, 3],
    [60, 103.3, 1.73, 3],
    [28.75, 27.52, 1.73, 4],
    [31.13, 35, 3.31, 3],
    [43.15, 60, 5.62, 1],
    [51.58, 74.59, 5.62, 1],
    [60, 87.57, 4.69, 2],
    [67.22, 97.51, 3.31, 3],
    [72.5, 103.3, 1.73, 4],
    [35, 16.7, 1.73, 4],
    [38.35, 22.49, 3.31, 4],
    [44.08, 32.43, 4.69, 2],
    [51.58, 45.41, 5.62, 1],
    [60, 60, 5.95, 0],
    [68.42, 74.59, 5.62, 1],
    [75.92, 87.57, 4.69, 2],
    [81.65, 97.51, 3.31, 4],
    [85, 103.3, 1.73, 4],
    [47.5, 16.7, 1.73, 4],
    [52.78, 22.49, 3.31, 3],
    [68.42, 45.41, 5.62, 1],
    [76.85, 60, 5.62, 1],
    [83.88, 73.78, 4.69, 2],
    [88.87, 85, 3.31, 3],
    [91.25, 92.48, 1.73, 4],
    [60, 16.7, 1.73, 3],
    [67.22, 22.49, 3.31, 3],
    [75.92, 32.43, 4.69, 2],
    [83.88, 46.22, 4.69, 2],
    [91.83, 60, 4.69, 2],
    [96.09, 72.5, 3.31, 3],
    [97.5, 81.65, 1.73, 3],
    [72.5, 16.7, 1.73, 4],
    [81.65, 22.49, 3.31, 4],
    [88.87, 35, 3.31, 3],
    [103.31, 60, 3.31, 4],
    [103.75, 70.83, 1.73, 4],
    [85, 16.7, 1.73, 4],
    [91.25, 27.52, 1.73, 4],
    [97.5, 38.35, 1.73, 3],
    [103.75, 49.17, 1.73, 4],
    [110, 60, 1.73, 4]
  ];
  // 선 위의 진한 점 4개. 선(LINE)이 지나는 순서대로 나타난다.
  var KEY_DOTS = [
    [31.13, 85, 4.51],
    [36.12, 46.22, 5.89],
    [60, 32.43, 5.89],
    [96.09, 47.5, 4.51]
  ];
  var LINE = '31.13,85.00 36.12,46.22 60.00,32.43 96.09,47.50';

  // 이미 본 세션이거나 저장소를 못 쓰면 아무것도 하지 않는다 (깜빡임도 없다).
  var show = false;
  try { show = !sessionStorage.getItem(SHOWN_KEY); } catch (e) {}
  if (!show) return;

  // 첫 화면이 그려지기 전에 흰 덮개부터 깐다(CSS의 html.splash-on::before). 레이어가 만들어지기 전에 뒤 화면이 번쩍 보이는 것을 막는다.
  root.classList.add('splash-on');

  function svgEl(tag, attrs) {
    var node = document.createElementNS(SVG_NS, tag);
    for (var name in attrs) node.setAttribute(name, attrs[name]);
    return node;
  }

  function circle(x, y, r, className, varName, varValue) {
    var node = svgEl('circle', { cx: x, cy: y, r: r, 'class': className });
    node.style.setProperty(varName, varValue);
    return node;
  }

  function build() {
    var splash = document.createElement('div');
    splash.className = 'splash';
    splash.setAttribute('aria-hidden', 'true');

    var svg = svgEl('svg', { viewBox: '0 0 120 120', 'class': 'splash-symbol' });
    DOTS.forEach(function (d) {
      var node = circle(d[0], d[1], d[2], 'd', '--ring', d[3]);
      node.setAttribute('fill-opacity', '0.55');
      svg.appendChild(node);
    });
    svg.appendChild(svgEl('polyline', {
      'class': 'splash-line', pathLength: '1', points: LINE, fill: 'none', stroke: 'currentColor',
      'stroke-width': '2.2', 'stroke-linecap': 'round', 'stroke-linejoin': 'round'
    }));
    KEY_DOTS.forEach(function (d, i) { svg.appendChild(circle(d[0], d[1], d[2], 'k', '--k', i)); });

    var name = document.createElement('span');
    name.className = 'splash-name';
    name.textContent = 'Brief It';
    splash.appendChild(svg);
    splash.appendChild(name);
    document.body.insertBefore(splash, document.body.firstChild);
    root.classList.add('splash-ready');   // 덮개를 레이어가 이어받는다
    return splash;
  }

  function start() {
    // 입구 검사가 다른 화면으로 보내는 중이면 이 화면에서는 보여 주지 않는다.
    // 안 그러면 떠날 화면에서 "본 것"으로 처리돼 정작 도착한 화면에서는 안 나온다.
    if (window.BriefItRedirecting) return;
    try { sessionStorage.setItem(SHOWN_KEY, '1'); } catch (e) {}
    var splash = build();

    function finish() {
      root.classList.remove('splash-on', 'splash-ready');
      splash.remove();
    }
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) { setTimeout(finish, 400); return; }

    // 서비스명 글꼴이 준비된 뒤 시작해야 기본 글꼴로 먼저 보이지 않는다. 너무 늦으면(0.5초) 그냥 시작한다.
    var fontReady = document.fonts ? document.fonts.load('700 22px "Space Grotesk"') : Promise.resolve();
    Promise.race([fontReady, new Promise(function (resolve) { setTimeout(resolve, 500); })]).then(function () {
      splash.classList.add('go');
      setTimeout(finish, 2400);   // 애니메이션 1.8초 + 유지 0.3초 + 사라짐 0.3초
    });
  }

  if (document.body) start();
  else document.addEventListener('DOMContentLoaded', start);
})();
