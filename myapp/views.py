from datetime import datetime
from django.contrib import messages
from django.contrib.auth import authenticate, logout, login
from django.contrib.auth.hashers import check_password
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User,Group

# Create your views here.
from django.views.decorators.csrf import csrf_exempt

from myapp.models import Police, Criminals, Criminaldetection, Objectdetection, Complaint, Authority


def loginpage_get(request):
    return render(request, "loginpage.html")


def loginpage_post(request):
    username=request.POST['username']
    password=request.POST['password']
    if not username or not password:
        messages.warning(request,'username and password must be required')
        return redirect('/myapp/loginpage_get/')
    check=authenticate(request,username=username,password=password)
    if check is not None:
        login(request,check)
        if check.groups.filter(name='admin').exists():
            return redirect('/myapp/adminindex_get/')
        elif check.groups.filter(name='police').exists():
            return redirect('/myapp/policeindex_get/')
        elif check.groups.filter(name='authority').exists():
            return redirect('/myapp/authority_home/')
        else:
            messages.warning(request,'invalid user')
            return redirect('/myapp/loginpage_get/')
    else:
        messages.warning(request, 'invalid username or password')
        return redirect('/myapp/loginpage_get/')


def addpolice_get(request):
    return render(request,"admin/addpolice.html")

def addpolice_post(request):
    name = request.POST['name']
    email = request.POST['email']
    photo = request.FILES['photo']
    phoneno = request.POST['phoneno']
    post = request.POST['post']
    place = request.POST['place']
    pin = request.POST['pin']

    password='1234'

    a=User.objects.create_user(username=email,password=password)
    a.groups.add(Group.objects.get(name='police'))
    a.save()

    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    fs.save(date, photo)
    path = fs.url(date)


    obj = Police()
    obj.USER = a
    obj.name = name
    obj.email = email
    obj.photo=path
    obj.phoneno = phoneno
    obj.post = post
    obj.place = place
    obj.pin = pin

    obj.save()
    return redirect('/myapp/viewpolice_get/#a')



def viewpolice_get(request):
    a=Police.objects.all()
    return render(request, "admin/viewpolice.html",{'data':a})


def deletepolice_get(request,id):
    Police.objects.get(id=id).delete()
    return redirect("/myapp/viewpolice_get/#a")



def editpolice_get(request,id):
    a=Police.objects.get(id=id)
    return render(request,"admin/editpolice.html",{'data':a})

def editpolice_post(request):
    id=request.POST['id']
    name = request.POST['name']
    email = request.POST['email']
    place = request.POST['place']
    post = request.POST['post']
    pin = request.POST['pin']
    phoneno = request.POST['phoneno']


    obj=Police.objects.get(id=id)
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, photo)
        path = fs.url(date)
        obj.photo=path

    obj.name = name
    obj.email = email
    obj.place = place
    obj.post = post
    obj.pin = pin
    obj.phoneno =phoneno
    obj.save()

    return redirect('/myapp/viewpolice_get/#a')



def add_authority_get(request):
    return render(request,"admin/add_authority.html")

def add_authority_post(request):
    authorityname = request.POST['authorityname']
    email = request.POST['email']
    photo = request.FILES['photo']
    phone = request.POST['phone']
    place = request.POST['place']
    pin = request.POST['pin']
    district=request.POST['district']
    state=request.POST['state']

    password='1234'

    a=User.objects.create_user(username=email,password=password)
    a.groups.add(Group.objects.get(name='authority'))
    a.save()

    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    fs.save(date, photo)
    path = fs.url(date)


    obj = Authority()
    obj.authorityname = authorityname
    obj.email = email
    obj.photo=path
    obj.phone = phone
    obj.place = place
    obj.pin = pin
    obj.district = district
    obj.state = state
    obj.AUTHUSER = a

    obj.save()
    return redirect('/myapp/view_authority_get/')


def view_authority_get(request):
    a=Authority.objects.all()
    return render(request, "admin/view_authority.html",{'data':a})


def delete_authority_get(request,id):
    Authority.objects.get(id=id).delete()
    return redirect("/myapp/view_authority_get/#a")



def edit_authority_get(request,id):
    a=Authority.objects.get(id=id)
    return render(request,"admin/edit_authority.html",{'data':a})


def edit_authority_post(request):
    id = request.POST['id']
    authorityname = request.POST['authorityname']
    email = request.POST['email']
    phone = request.POST['phone']
    place = request.POST['place']
    pin = request.POST['pin']
    district=request.POST['district']
    state=request.POST['state']

    # password='1234'
    #
    # a=User.objects.create_user(username=email,password=password)
    # a.groups.add(Group.objects.get(name='authority'))
    # a.save()



    obj = Authority.objects.get(id=id)
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, photo)
        path = fs.url(date)
        obj.photo = path

    obj.authorityname = authorityname
    obj.email = email
    obj.phone = phone
    obj.place = place
    obj.pin = pin
    obj.district = district
    obj.state = state
    # obj.AUTHUSER = a

    obj.save()
    return redirect('/myapp/view_authority_get/#a')






def adminpassword_get(request):
    return render(request,"admin/adminchangepassword.html")

def adminpassword_post(request):
        current_password = request.POST['current_password']
        newpassword = request.POST['new_password']
        confirmpassword = request.POST['confirm_password']
        # a = req.user
        # print(current_password)
        # print('jnjin',a)
        if check_password(current_password, request.user.password):
            if newpassword == confirmpassword:
                user = request.user
                user.set_password(newpassword)
                user.save()
                logout(request)
                messages.success(request, "Password Changed Successfuly!!")
                return redirect('/myapp/loginpage_get/')
            else:
                messages.error(request, "New and Confirm password do not match")
                return redirect('/myap/adminpassword_get/')
        else:
            messages.error(request, "Current password not correct")
            return redirect('/myapp/adminpassword_get/')



def adm_view_complaint(request):
    data=Complaint.objects.all()
    l=[]
    for i in data:
        a=User.objects.get(id=i.AUTHUSER.id)
        if Authority.objects.filter(AUTHUSER=a.id).exists():
            aa=Authority.objects.get(AUTHUSER=i.AUTHUSER.id).authorityname
            l.append({
                'id':i.id,
                'name':aa,
                'date':i.date,
                'complaint':i.complaint,
                'reply':i.reply,
                'status':i.status,
                'type':'authority'


            })
        elif Police.objects.filter(AUTHUSER=a.id).exists():
            aa = Police.objects.get(AUTHUSER=i.AUTHUSER.id).name
            l.append({
                'id': i.id,
                'name': aa,
                'date': i.date,
                'complaint': i.complaint,
                'reply': i.reply,
                'status': i.status,
                'type':'police'

            })


    return render(request,'admin/viewcomplaint.html',{'data':l})


def send_reply(request,id):
    return render(request,'admin/send reply.html',{'id':id})

def send_reply_post(request):
    id=request.POST['id']
    reply=request.POST['reply']
    Complaint.objects.filter(id=id).update(status='replied',reply=reply)
    return redirect('/myapp/adm_view_complaint/#a')



def policechangepassword_get(request):
    return render(request,"police/policechangepassword.html")


def policechangepassword_post(request):
    current_password = request.POST['currentpassword']
    newpassword = request.POST['new']
    confirmpassword = request.POST['confirm']
    # a = req.user
    # print(current_password)
    # print('jnjin',a)
    if check_password(current_password,request.user.password):
        if newpassword == confirmpassword:
            user = request.user
            user.set_password(newpassword)
            user.save()
            logout(request)
            messages.success(request, "Password Changed Successfuly!!")
            return redirect('/myapp/loginpage_get/')
        else:
            messages.error(request, "New and Confirm password do not match")
            return redirect('/myapp/policechangepassword_get/')
    else:
        messages.error(request, "Current password not correct")
        return redirect('/myapp/police/policechangepassword_get/')


def viewcriminals_admin_get(request):
    a = Criminals.objects.all()
    return render(request,'admin/viewcriminals.html',{'data':a})


def viewcriminals_police_get(request):
    a=Criminals.objects.all()
    return render(request,"police/view_criminal.html",{'data':a})


def addcriminal_get(request):
    return render(request,"police/add_criminal.html")


def addcriminal_post(request):
    criminalname = request.POST['criminalname']
    photo=request.FILES['photo']
    identification=request.POST['identification']
    dob=request.POST['dob']
    offense = request.POST['offense']
    height = request.POST['height']
    weight = request.POST['weight']
    gender=request.POST['gender']
    phoneno = request.POST['phoneno']
    # id=request.POST['id']

    id=request.user
    data1=User.objects.get(id=id)



    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    fs.save(date, photo)
    path = fs.url(date)


    obj = Criminals()
    obj.criminalname = criminalname
    obj.photo = path
    obj.identification = identification
    obj.dob = dob
    obj.offense = offense
    obj.height = height
    obj.weight = weight
    obj.gender = gender
    obj.phoneno = phoneno
    obj.USER=data1
    # obj.POLICE=Police.objects.get(USER=request.user )

    obj.save()
    return redirect('/myapp/viewcriminals_police_get/')


def adminhome_get(request):
    return render(request,"admin/index.html")

def policehome_get(request):
    return render(request,"police/indexpolice.html")

def viewcriminaldetection_get(request):
    a=Criminaldetection.objects.all()
    return render(request,"admin/viewcriminaldetection.html",{'data':a})


def viewobjectdetection_get(request):
    a=Objectdetection.objects.all()
    return render(request,"admin/viewobjectdetection.html",{'data':a})


def viewcriminaldetectionpolice_get(request):
    a=Criminaldetection.objects.all()
    return render(request,"police/viewcriminaldetectionpolice.html",{'data':a})



def policeH_get(request):
    return render(request,"police/policeH.html")


def adminindex_get(request):
    return render(request,"admin/adminindex.html")


def policeindex_get(request):
    return render(request,"police/policeindex.html")


def authority_home(request):
    return render(request,'authority/authority_home.html')


def authority_change_password_get(request):
    return render(request,'authority/change_password.html')


def authority_change_password_post(request):
    old_password = request.POST['password1']
    new_password = request.POST['password2']
    confirm_password = request.POST['password3']
    data=request.user
    if data.check_password(old_password):
        if new_password == confirm_password:
            data.set_password(new_password)
            data.save()
            return redirect('/myapp/loginpage_get/')
        else:
            messages.error(request,'Passwords do not match')
            return redirect('/myapp/authority_home/')
    else:
        messages.error(request,'Invalid Password')
        return redirect('/myapp/authority_home/')


def view_police_complaint_get(request):
    a=Complaint.objects.all()
    return render(request,"authority/view_police_complaint.html",{'data':a})


def send_reply_police_get(request,id):
    obj=Complaint.objects.get(id=id)
    return render(request, "authority/send_reply_police.html", {'data':obj})

def send_reply_police_post(request):
    id=request.POST['id']
    reply=request.POST['reply']

    obj = Complaint.objects.get(id=id)
    obj.reply=reply
    obj.status="replied"
    obj.save()

    return redirect("/myapp/view_police_complaint_get/")


def view_complaintreply_get(request):
    data=Complaint.objects.filter(AUTHUSER_id=request.user.id)
    return render(request,"authority/view_complaintreply.html",{'data':data})


def sendcomplaint_admin_get(request):
    return render(request, "authority/send_complaint_admin.html")


def sendcomplaint_admin_post(request):
    complaint = request.POST['complaint']

    obj = Complaint()
    obj.reply = 'pending'
    obj.status = "pending"
    obj.date = datetime.now().date()
    obj.complaint = complaint
    obj.AUTHUSER = User.objects.get(id=request.user.id)
    obj.save()

    return redirect("/myapp/view_complaintreply_get/#a")



def view_policedetails_get(request):
    a=Police.objects.all()
    return render(request, "authority/view_policedetails.html",{'data':a})


def authority_add_criminal_get(request):
    return render(request, "authority/authority_add_criminal.html")

def authority_add_criminal_post(request):
    criminalname = request.POST['criminalname']
    photo=request.FILES['photo']
    identification=request.POST['identification']
    dob=request.POST['dob']
    offense = request.POST['offense']
    height = request.POST['height']
    weight = request.POST['weight']
    gender=request.POST['gender']
    phoneno = request.POST['phoneno']
    # id=request.POST['id']

    id=request.user.id
    data1=User.objects.get(id=id)


    fs = FileSystemStorage()
    date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
    fs.save(date, photo)
    path = fs.url(date)


    obj = Criminals()
    obj.criminalname = criminalname
    obj.photo = path
    obj.identification = identification
    obj.dob = dob
    obj.offense = offense
    obj.height = height
    obj.weight = weight
    obj.gender = gender
    obj.phoneno = phoneno
    obj.USER=data1
    # obj.POLICE=Police.objects.get(USER=request.user )

    obj.save()
    return redirect('/myapp/authority_view_criminals_get/#a')


def authority_view_criminals_get(request):
    a=Criminals.objects.all()
    return render(request, "authority/authority_view_criminal.html", {'data':a})


def authority_delete_criminal_get(request,id):
    Criminals.objects.filter(id=id).delete()
    return redirect("/myapp/authority_view_criminals_get/#a")



def authority_edit_criminal_get(request,id):
    a=Criminals.objects.get(id=id)
    return render(request,"authority/authority_edit_criminal.html",{'data':a})


def authority_edit_criminal_post(request):
    id = request.POST['id']
    criminalname = request.POST['criminalname']
    identification = request.POST['identification']
    dob = request.POST['dob']
    offense = request.POST['offense']
    height = request.POST['height']
    weight = request.POST['weight']
    gender = request.POST['gender']
    phoneno = request.POST['phoneno']


    obj = Criminals.objects.get(id=id)
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        fs = FileSystemStorage()
        date = datetime.now().strftime('%Y%m%d%H%M%S') + '.jpg'
        fs.save(date, photo)
        path = fs.url(date)
        obj.photo = path

    obj.criminalname = criminalname
    obj.identification = identification
    obj.dob = dob
    obj.offense = offense
    obj.height = height
    obj.weight = weight
    obj.gender = gender
    obj.phoneno = phoneno
    obj.save()

    return redirect('/myapp/authority_view_criminals_get/#a')


def authority_view_criminaldetection_get(request):
    a=Criminaldetection.objects.all()
    return render(request,"authority/authority_view_criminal_detection.html",{'data':a})


def authority_view_objectdetection_get(request):
    a=Objectdetection.objects.all()
    return render(request,"authority/authority_view_object_detection_rail.html",{'data':a})


def authority_view_profile_get(request):
    a=Authority.objects.get(AUTHUSER=request.user)
    return render(request,"authority/view_profile.html",{'data':a})



#=================Police====================

@csrf_exempt
def and_login_post(request):
    username=request.POST['name']
    password=request.POST['password']
    check=authenticate(request,username=username,password=password)
    if check is not None:
        login(request,check)
        if check.groups.filter(name='police').exists():
            obj=Police.objects.get(USER=request.user.id)
            return JsonResponse({'status':'ok','lid':str(request.user.id),"photo":obj.photo,"name":obj.name,"mail":obj.email})
        else:
            return JsonResponse({'status':'no'})
    else:
        return JsonResponse({'status': 'no'})

@csrf_exempt
def and_profile(request):
    lid=request.POST['lid']
    data=Police.objects.get(USER_id=lid)
    return JsonResponse({'status': 'ok',
                         'name':data.name,
                         'place':data.place,
                         'photo':data.photo,
                         'gmail':data.email,
                         'pin':data.pin,
                         'phone':data.phoneno,
                         'post':data.post
                        })
@csrf_exempt
def and_change_password(request):
    lid=request.POST['lid']
    currentpassword=request.POST['currentpassword']
    changepassword=request.POST['changepassword']
    confirmpassword=request.POST['confirmpassword']
    user=User.objects.get(id=lid)
    if user.check_password(currentpassword):
        if changepassword == confirmpassword:
            user.set_password(changepassword)
            user.save()
        return JsonResponse({'status':'ok','lid':str(lid)})
    else :
        return  JsonResponse({'status':'no'})

@csrf_exempt
def and_criminal_view_noti(request):
    nid=request.POST['nid']
    print(nid)
    from datetime import datetime,timedelta
    # today = datetime.now().date()  # Today's date
    # two_days_later = today + timedelta(days=2)
    # print(two_days_later)
    dd=Criminaldetection.objects.filter(id__gt=nid,date=datetime.now().date()).order_by('id')
    if dd.exists():
        f=dd[0]
        print(f.id)
        # return JsonResponse({"status":"ok",'nid':f.id,'message':"Prisoner detected on camera: "+f.PRISONER.name })
        return JsonResponse({"status":"ok",'nid':f.id,'message':f.CRIMINAL.criminalname +" detected on camera"})
    else:
        return JsonResponse({"status": "no"})

@csrf_exempt
def and_criminal_view_alerts(request):
    data=Criminaldetection.objects.all().order_by('id')
    l=[]
    for i in data:
        l.append({
            'id':i.id,
            'date':i.date,
            'time':i.time,
            'name':i.CRIMINAL.criminalname,
            'photo':i.photo
        })
    return JsonResponse({'status': 'ok', 'data':l})


@csrf_exempt
def and_send_complaint(request):
    id = request.POST['lid']
    complaint = request.POST['complaint']
    from datetime import datetime

    data = Complaint()
    data.complaint = complaint
    data.date = datetime.now().today()
    data.reply ='pending'
    data.status = 'pending'
    data.AUTHUSER = User.objects.get(USER=id)
    data.save()
    return JsonResponse({'status': 'ok'})


@csrf_exempt
def and_view_reply(request):
    id = request.POST['lid']
    data = Complaint.objects.filter(CUSTOMER__USER_id=id)
    l = []
    for i in data:
        l.append({'id':i.id,'date':i.date,'complaint':i.complaint,'status':i.status,'reply':i.reply})

    return JsonResponse({'status':'ok','data':l})


