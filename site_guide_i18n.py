# Übersetzte Fassungen der Anleitung /check-usb-c-speed unter /<sprache>/check-usb-c-speed.
# Läuft am Ende von site_i18n (aus site_build.py). Inhalt = Übersetzung der englischen Seite, nichts dazu.
import os
os.chdir('/Users/diegobrugger/kabeltempo/site')
P = 'check-usb-c-speed'
D = 'https://github.com/diegobruegger-prog/cablepeek/releases/latest/download/CablePeek.zip'
HL = {'en': 'en', 'de': 'de', 'fr': 'fr', 'es': 'es', 'ja': 'ja', 'ko': 'ko', 'zh': 'zh-Hans'}
NAMES = {'en': 'English', 'de': 'Deutsch', 'fr': 'Français', 'es': 'Español', 'ja': '日本語', 'ko': '한국어', 'zh': '简体中文'}

C = {
'de': dict(
 title='USB-C-Kabel-Tempo am Mac prüfen', desc='Drei Wege, um am Mac zu sehen, wie schnell ein USB-C-Kabel wirklich ist: Systeminformationen, Terminal und die Gratis-App CablePeek.',
 h1='Wie schnell ist dein USB-C-Kabel?', lead='USB-C-Kabel sehen gleich aus, aber manche können nur USB 2. So siehst du am Mac das echte Tempo.',
 s1h='1. Systeminformationen', s1='Halte die Wahltaste gedrückt, klicke auf das Apple-Menü und wähle «Systeminformationen». Klicke unter «Hardware» auf «USB» oder «Thunderbolt/USB4» und wähle dein Laufwerk. Das Tempo dort ist das, was die Verbindung ausgehandelt hat.',
 s2h='2. Terminal', s2a='Das listet jedes USB-Gerät mit seinem Tempo auf:', s2b='Und das zeigt, was das Ladegerät liefert:',
 s3h='3. CablePeek', s3='Eine Gratis-App, die das Tempo direkt beim Einstecken neben dem Anschluss zeigt, mit der Dauer für 100 GB und der Leistung des Ladegeräts. Fahre später an den Bildschirmrand, um es wieder zu sehen oder das Laufwerk auszuwerfen.',
 btn='Für Mac herunterladen', req='Gratis für Apple Silicon. macOS 14 oder neuer.', dl='Download',
 s4h='Was die Zahlen bedeuten', n480='USB 2. Rund 42 Minuten für 100 GB. Häufig bei Ladekabeln.', n5='USB 3. Rund 4 Minuten für 100 GB.', n10='USB 3.2 Gen 2. Rund 2 Minuten für 100 GB.', n40='Thunderbolt oder USB4. Schneller als die meisten einzelnen Laufwerke.',
 best='Bestfall, geschätzt aus dem Verbindungstempo. Echte Laufwerke können langsamer sein.',
 s5h='Liegt es am Kabel?', s5='Das Tempo ist immer das langsamste von Kabel, Anschluss und Gerät. Tausche zuerst das Kabel. Bleibt das Tempo tief, bremst das Laufwerk oder der Anschluss. Viele Kabel haben einen kleinen Chip, der angibt, was sie können, und CablePeek liest ihn, wenn er da ist.',
 foot='Gemacht in der Schweiz. Nicht mit Apple verbunden. Diese Seite zählt Besuche und Downloads ohne Cookies und ohne persönliche Daten.',
 home='Zur Startseite'),
'fr': dict(
 title='Vérifier la vitesse d’un câble USB-C sur Mac', desc='Trois façons de voir la vitesse réelle d’un câble USB-C sur Mac : Informations système, Terminal et l’app gratuite CablePeek.',
 h1='Votre câble USB-C est-il rapide ?', lead='Les câbles USB-C se ressemblent, mais certains ne font que de l’USB 2. Voici comment voir la vitesse réelle sur un Mac.',
 s1h='1. Informations système', s1='Maintenez la touche Option, cliquez sur le menu Apple et choisissez Informations système. Sous Matériel, cliquez sur USB ou Thunderbolt/USB4 et sélectionnez votre disque. La vitesse affichée est celle que la connexion a négociée.',
 s2h='2. Terminal', s2a='Ceci liste chaque appareil USB avec sa vitesse :', s2b='Et ceci montre ce que fournit le chargeur :',
 s3h='3. CablePeek', s3='Une app gratuite qui affiche la vitesse à côté du port dès que vous branchez, avec le temps pour 100 Go et la puissance du chargeur. Survolez plus tard le bord de l’écran pour la revoir ou éjecter le disque.',
 btn='Télécharger pour Mac', req='Gratuit pour Apple Silicon. macOS 14 ou ultérieur.', dl='Télécharger',
 s4h='Ce que veulent dire les chiffres', n480='USB 2. Environ 42 minutes pour 100 Go. Fréquent sur les câbles de charge.', n5='USB 3. Environ 4 minutes pour 100 Go.', n10='USB 3.2 Gen 2. Environ 2 minutes pour 100 Go.', n40='Thunderbolt ou USB4. Plus rapide que la plupart des disques.',
 best='Dans le meilleur cas, estimé d’après la vitesse de connexion. Un vrai disque peut être plus lent.',
 s5h='Est-ce le câble ?', s5='La vitesse est toujours celle du maillon le plus lent : câble, port ou appareil. Changez d’abord de câble. Si la vitesse reste basse, c’est le disque ou le port qui limite. Beaucoup de câbles ont une petite puce qui indique ce qu’ils savent faire, et CablePeek la lit quand elle existe.',
 foot='Fait en Suisse. Sans lien avec Apple. Ce site compte les visites et les téléchargements sans cookies ni données personnelles.',
 home='Accueil'),
'es': dict(
 title='Cómo comprobar la velocidad de un cable USB-C en Mac', desc='Tres formas de ver lo rápido que es de verdad un cable USB-C en un Mac: Información del sistema, Terminal y la app gratuita CablePeek.',
 h1='¿Qué tan rápido es tu cable USB-C?', lead='Los cables USB-C parecen iguales, pero algunos solo hacen USB 2. Así ves la velocidad real en un Mac.',
 s1h='1. Información del sistema', s1='Mantén pulsada la tecla Opción, haz clic en el menú Apple y elige Información del sistema. En Hardware, haz clic en USB o Thunderbolt/USB4 y selecciona tu disco. La velocidad que aparece es la que negoció la conexión.',
 s2h='2. Terminal', s2a='Esto muestra cada dispositivo USB con su velocidad:', s2b='Y esto muestra lo que entrega el cargador:',
 s3h='3. CablePeek', s3='Una app gratuita que muestra la velocidad junto al puerto en cuanto conectas, con lo que tardarían 100 GB y la potencia del cargador. Más tarde, pasa el puntero por el borde de la pantalla para verla otra vez o expulsar el disco.',
 btn='Descargar para Mac', req='Gratis para Apple Silicon. macOS 14 o posterior.', dl='Descargar',
 s4h='Qué significan los números', n480='USB 2. Unos 42 minutos para 100 GB. Habitual en cables de carga.', n5='USB 3. Unos 4 minutos para 100 GB.', n10='USB 3.2 Gen 2. Unos 2 minutos para 100 GB.', n40='Thunderbolt o USB4. Más rápido que la mayoría de discos.',
 best='En el mejor caso, estimado a partir de la velocidad de conexión. Un disco real puede ir más lento.',
 s5h='¿Es el cable?', s5='La velocidad siempre es la del más lento entre cable, puerto y dispositivo. Cambia primero el cable. Si la velocidad sigue baja, el límite es el disco o el puerto. Muchos cables tienen un pequeño chip que indica lo que pueden hacer, y CablePeek lo lee cuando está.',
 foot='Hecho en Suiza. Sin relación con Apple. Este sitio cuenta visitas y descargas sin cookies ni datos personales.',
 home='Inicio'),
'ja': dict(
 title='MacでUSB-Cケーブルの速度を確認する方法', desc='MacでUSB-Cケーブルの本当の速度を確かめる3つの方法：システム情報、ターミナル、無料アプリCablePeek。',
 h1='そのUSB-Cケーブル、<br class="d">本当に速い？', lead='USB-Cケーブルは見た目が同じでも、USB 2しか出ないものがあります。Macで実際の速度を確かめる方法です。',
 s1h='1. システム情報', s1='Optionキーを押しながらアップルメニューをクリックし、「システム情報」を選びます。「ハードウェア」の「USB」または「Thunderbolt/USB4」をクリックしてドライブを選択します。そこに出る速度が、接続でネゴシエートされた速度です。',
 s2h='2. ターミナル', s2a='すべてのUSB機器と、その速度を一覧表示します：', s2b='充電器が供給している電力を表示します：',
 s3h='3. CablePeek', s3='つないだ瞬間にポートの横へ速度を表示する無料アプリです。100 GBにかかる時間と充電器のワット数も出ます。あとから画面の端にポインタを置けば、もう一度表示したりドライブを取り出したりできます。',
 btn='Mac版をダウンロード', req='Apple Silicon用、無料。macOS 14以降。', dl='ダウンロード',
 s4h='数字の意味', n480='USB 2。100 GBで約42分。充電用ケーブルによくあります。', n5='USB 3。100 GBで約4分。', n10='USB 3.2 Gen 2。100 GBで約2分。', n40='ThunderboltまたはUSB4。たいていのドライブ単体より速い。',
 best='リンク速度から見積もった最良の値です。実際のドライブはもっと遅いことがあります。',
 s5h='ケーブルのせい？', s5='速度は、ケーブル・ポート・機器のうち一番遅いものに合わせて決まります。まずケーブルを替えてみてください。それでも遅ければ、ドライブかポートが原因です。多くのケーブルには対応速度を記録した小さなチップがあり、CablePeekはそれがあれば読み取ります。',
 foot='スイスで制作。Appleとは関係ありません。このサイトはCookieや個人データを使わずに訪問数とダウンロード数を数えています。',
 home='ホーム'),
'ko': dict(
 title='Mac에서 USB-C 케이블 속도 확인하는 방법', desc='Mac에서 USB-C 케이블의 실제 속도를 확인하는 세 가지 방법: 시스템 정보, 터미널, 무료 앱 CablePeek.',
 h1='그 USB-C 케이블,<br class="d"> 정말 빠를까?', lead='USB-C 케이블은 겉모습이 같아도 USB 2 속도만 나오는 것이 있습니다. Mac에서 실제 속도를 확인하는 방법입니다.',
 s1h='1. 시스템 정보', s1='Option 키를 누른 채 Apple 메뉴를 클릭하고 시스템 정보를 선택하세요. 하드웨어 아래의 USB 또는 Thunderbolt/USB4를 클릭하고 드라이브를 선택합니다. 여기에 표시되는 속도가 연결에서 협상된 속도입니다.',
 s2h='2. 터미널', s2a='모든 USB 기기와 그 속도를 보여 줍니다:', s2b='충전기가 공급하는 전력을 보여 줍니다:',
 s3h='3. CablePeek', s3='꽂는 순간 포트 옆에 속도를 보여 주는 무료 앱입니다. 100 GB를 옮기는 데 걸리는 시간과 충전기 와트도 함께 나옵니다. 나중에 화면 가장자리에 포인터를 올리면 다시 보거나 드라이브를 추출할 수 있습니다.',
 btn='Mac용 다운로드', req='Apple Silicon용 무료. macOS 14 이상.', dl='다운로드',
 s4h='숫자의 의미', n480='USB 2. 100 GB에 약 42분. 충전 케이블에 흔합니다.', n5='USB 3. 100 GB에 약 4분.', n10='USB 3.2 Gen 2. 100 GB에 약 2분.', n40='Thunderbolt 또는 USB4. 대부분의 드라이브 하나보다 빠릅니다.',
 best='연결 속도로 추정한 최상의 값입니다. 실제 드라이브는 더 느릴 수 있습니다.',
 s5h='케이블 때문일까?', s5='속도는 항상 케이블, 포트, 기기 중 가장 느린 쪽을 따릅니다. 먼저 케이블을 바꿔 보세요. 그래도 느리면 드라이브나 포트가 한계입니다. 많은 케이블에는 성능을 기록한 작은 칩이 있고, CablePeek은 칩이 있으면 읽어 냅니다.',
 foot='스위스에서 만들었습니다. Apple과 관련이 없습니다. 이 사이트는 쿠키나 개인 정보 없이 방문 수와 다운로드 수를 셉니다.',
 home='홈'),
'zh': dict(
 title='如何在 Mac 上查看 USB-C 线的速度', desc='在 Mac 上查看 USB-C 线真实速度的三种方法：系统信息、终端和免费应用 CablePeek。',
 h1='你的 USB-C 线<br class="d">到底有多快？', lead='USB-C 线看起来都一样，但有些只支持 USB 2。下面教你在 Mac 上查看真实速度。',
 s1h='1. 系统信息', s1='按住 Option 键，点按苹果菜单，选择“系统信息”。在“硬件”下点按“USB”或“雷雳/USB4”，然后选择你的硬盘。这里显示的速度就是连接协商出的速度。',
 s2h='2. 终端', s2a='列出每个 USB 设备及其速度：', s2b='显示充电器提供的功率：',
 s3h='3. CablePeek', s3='一款免费应用，插入的瞬间就在接口旁显示速度，还会显示传输 100 GB 所需的时间和充电器功率。之后把指针移到屏幕边缘，就能再次查看或推出硬盘。',
 btn='下载 Mac 版', req='免费，适用于 Apple 芯片。macOS 14 或更高版本。', dl='下载',
 s4h='这些数字的含义', n480='USB 2。100 GB 约需 42 分钟。充电线常见。', n5='USB 3。100 GB 约需 4 分钟。', n10='USB 3.2 Gen 2。100 GB 约需 2 分钟。', n40='雷雳或 USB4。比大多数单块硬盘都快。',
 best='根据连接速度估算的最佳情况。实际硬盘可能更慢。',
 s5h='是线的问题吗？', s5='速度总是取决于线、接口和设备中最慢的那一个。先换一根线试试。如果速度还是很低，瓶颈就在硬盘或接口。很多线里有一颗小芯片，记录了它的能力，CablePeek 能读取这颗芯片。',
 foot='瑞士制作。与 Apple 无关。本站统计访问和下载次数，不使用 Cookie，也不收集个人数据。',
 home='首页'),
}
FAV = open('check-usb-c-speed.html').read().split('<link rel="icon"', 1)[1].split('>', 1)[0]
FAV = '<link rel="icon"' + FAV + '>'
TRACK = open('check-usb-c-speed.html').read().split('<script>(function(){', 1)[1].split('</script>', 1)[0]
TRACK = '<script>(function(){' + TRACK + '</script>'

def url(l): return f'https://cablepeek.pages.dev/{"" if l == "en" else l + "/"}{P}'
def alts():
    return ''.join(f'<link rel="alternate" hreflang="{HL[l]}" href="{url(l)}">' for l in HL) + f'<link rel="alternate" hreflang="x-default" href="{url("en")}">'
def switch(cur):
    return '<div class="g">' + ' · '.join(NAMES[l] if l == cur else f'<a href="{url(l)[len("https://cablepeek.pages.dev"):]}">{NAMES[l]}</a>' for l in HL) + '</div>'

for l, t in C.items():
    h = f'''<!doctype html><html lang="{HL[l]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><link rel="stylesheet" href="/styles.css?v=17">
<meta name="description" content="{t['desc']}"><link rel="canonical" href="{url(l)}">{alts()}{FAV}</head><body>
<nav><div class="w"><a href="/{l}/" style="color:inherit;text-decoration:none"><b>CablePeek</b></a><a class="btn" href="{D}">{t['dl']}</a></div></nav>
<header class="hero"><div class="w"><h1>{t['h1']}</h1><p>{t['lead']}</p></div></header>
<section><div class="w"><h2>{t['s1h']}</h2><p>{t['s1']}</p></div></section>
<section><div class="w"><h2>{t['s2h']}</h2><p>{t['s2a']}</p><div class="g brew"><code>system_profiler SPUSBHostDataType</code></div><p>{t['s2b']}</p><div class="g brew"><code>system_profiler SPPowerDataType | grep Wattage</code></div></div></section>
<section><div class="w"><h2>{t['s3h']}</h2><p>{t['s3']}</p><a class="btn" href="{D}">{t['btn']}</a><div class="g">{t['req']}</div></div></section>
<section><div class="w"><h2>{t['s4h']}</h2><div class="list"><div><b>480 Mb/s</b><span>{t['n480']}</span></div><div><b>5 Gb/s</b><span>{t['n5']}</span></div><div><b>10 Gb/s</b><span>{t['n10']}</span></div><div><b>40 Gb/s</b><span>{t['n40']}</span></div></div><div class="g">{t['best']}</div></div></section>
<section><div class="w"><h2>{t['s5h']}</h2><p>{t['s5']}</p></div></section>
<section><div class="w">{switch(l)}</div></section>
<div class="w"><footer>{t['foot']}</footer></div>
{TRACK}</body></html>'''
    os.makedirs(l, exist_ok=True)
    open(f'{l}/{P}.html', 'w').write(h)
    # Übersetzte Startseite verlinkt auf die übersetzte Anleitung
    hp = open(f'{l}/index.html').read()
    assert f'href="/{P}"' in hp, l
    open(f'{l}/index.html', 'w').write(hp.replace(f'href="/{P}"', f'href="/{l}/{P}"'))

# Englische Anleitung kennt ihre Übersetzungen
e = open(f'{P}.html').read()
if 'hreflang' not in e:
    e = e.replace('</head>', alts() + '</head>', 1)
    e = e.replace('\n<div class="w"><footer>', f'\n<section><div class="w">{switch("en")}</div></section>\n<div class="w"><footer>', 1)
    open(f'{P}.html', 'w').write(e)
print('guides ok', list(C))
