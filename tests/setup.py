# One-step setup: paste the chapter (sorts by itself), choose all photo pages at once (added by themselves).
import sys, os, glob
from playwright.sync_api import sync_playwright
app=os.path.abspath(sys.argv[1]); W=int(sys.argv[2]); txt=open(sys.argv[3]).read() if sys.argv[3]!='none' else ''; shots=sys.argv[4:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True).new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script(f"localStorage.setItem('walkid','{W}')")
    pg.goto('file://'+app); pg.wait_for_timeout(1000)
    pg.locator('#guidebtn').click(); pg.wait_for_timeout(300)
    print('title:', pg.locator('#setuptitle').inner_text(), '|', pg.locator('#setupphotomsg').inner_text())
    if txt:
        pg.locator('#setuppaste').fill(txt); pg.wait_for_timeout(1500)
        print('text:', pg.locator('#setuptextmsg').inner_text(), '| box empty:', pg.locator('#setuppaste').input_value()=='')
    if shots:
        pg.set_input_files('#setupfiles', shots); pg.wait_for_timeout(4000+1500*len(shots))
        print('photos:', pg.locator('#setupphotomsg').inner_text().replace('\n',' | '))
        print('stops with photos:', pg.evaluate("Object.keys(bphotos).filter(k=>bphotos[k].length).join(',')"))
    print('status:', pg.locator('#setupstatus').inner_text(), '|', pg.locator('#textstatus').inner_text(), '|', pg.locator('#photostatus').inner_text())
    pg.screenshot(path=f'setup{W}.png')
    print('errors', errs); assert not errs
    b.close()
