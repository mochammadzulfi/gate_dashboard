from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import ScanLog
from django.db.models.functions import TruncHour
from django.db.models import Count
import json


def dashboard(request):

    scans = ScanLog.objects.order_by('-created_at')[:10]

    scan_today = ScanLog.objects.count()

    invalid_scan = ScanLog.objects.filter(status="INVALID").count()

    gate_status = "OPEN"

    context = {
        "gate_status": gate_status,
        "scan_today": scan_today,
        "invalid_scan": invalid_scan,
        "recent_scans": scans
    }

    return render(request, "dashboard/index.html", context)



@csrf_exempt
def scan_api(request):

    if request.method == "POST":

        data = json.loads(request.body)

        serial = data.get("serial")
        status = data.get("status")

        ScanLog.objects.create(
            serial_number=serial,
            status=status
        )

        return JsonResponse({"message": "scan saved"})


    return JsonResponse({"message": "POST only"})
    
def latest_scans(request):

    scans = ScanLog.objects.order_by('-created_at')[:10]

    data = []

    for s in scans:
        data.append({
            "serial": s.serial_number,
            "status": s.status,
            "time": s.created_at.strftime("%H:%M:%S")
        })

    return JsonResponse(data, safe=False)

def scan_chart(request):

    data = (
        ScanLog.objects
        .annotate(hour=TruncHour('created_at'))
        .values('hour')
        .annotate(total=Count('id'))
        .order_by('hour')
    )

    labels = []
    values = []

    for d in data:
        labels.append(d['hour'].strftime("%H:00"))
        values.append(d['total'])

    return JsonResponse({
        "labels": labels,
        "values": values
    })