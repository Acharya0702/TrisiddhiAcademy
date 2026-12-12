from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Enquiry

@csrf_exempt
def submit_enquiry(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        Enquiry.objects.create(
            name=data.get('name'),
            phone=data.get('phone'),
            course_type=data.get('formType'),
            class_or_course=data.get('academicClass') or data.get('computerCourse')
        )
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'failed'})