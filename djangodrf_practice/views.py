from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from .models import *
from django.core.paginator import Paginator
from .serializer import *



@api_view(['POST'])
def registration(request):
    username = request.data.get('username')
    # age = request.data.get('age')
    # phone = request.data.get('phone')
    # about = request.data.get('about')
    password = request.data.get('password')
    password2 = request.data.get('password2')


    if not username or not password:
        return Response({'error': 'Fill all the fileds'}, status=status.HTTP_400_BAD_REQUEST)
    if password != password2:
        return Response({'error': 'Password is unmatching'}, status=status.HTTP_400_BAD_REQUEST)
    if User.objects.filter(username=username).exists():
         return Response({'error': 'This username is already taken'}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(
        username=username,
        # age=age,
        # phone=phone,
        password=password
    )
    return Response({'message': 'User created successfully'}, status=status.HTTP_201_CREATED)




@api_view(['POST'])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')


    if not username or not password:
            return Response({'error': 'Fill all the fileds'}, status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(request, username=username, password=password)

    if user is not None:
        login(request, user)
        return Response({'message': 'User login successfully'}, status=status.HTTP_200_OK)
    return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)






@api_view(['GET'])
@login_required
def logout_user(request):
    logout(request)
    return Response({'message': 'User logout successfully'}, status=status.HTTP_200_OK)




@api_view(['GET'])
def vacancy_list(request):
    vac = Vacancy.objects.all()

    title = request.query_params.get('title')
    if title:
         vac = vac.filter(title__icontains=title)
    desc = request.query_params.get('desc')
    if desc:
         vac = vac.filter(caption__icontains=desc)


    page_num = request.query_params.get('page', 1)
    rows = request.query_params.get('rows', 3)
    paginator = Paginator(vac, rows)
    page = paginator.get_page(page_num)


    serializer = PostSerializer(vac, many=True)

    return Response({
         'total_posts': paginator.count,
         'total_pages': paginator.num_pages,
         'previous_page': page.previous_page_number() if page.has_previous() else None,
         'current_page': page_num,
         'next_page': page.next_page_number() if page.has_next() else None,
         'results': serializer.data
    })




    
    
@api_view(['POST'])
@login_required
def create_category(request):
    category_name = request.data.get('category_name')

    if not category_name:
        return Response({'error': 'Fill the fields'}, status=status.HTTP_400_BAD_REQUEST)

    cat = Category.objects.create(
         category_name=category_name
    )
    return Response({'message': 'Category created successfully'}, status=status.HTTP_201_CREATED)




@api_view(['DELETE'])
def delete_category(request, id):
    cat = Category.objects.filter(id=id).first()

    if not cat:
         return Response({'error': 'Category not found'}, status=status.HTTP_404_NOT_FOUND)
    cat.delete()
    return Response({'message': 'Category deleted'}, status=status.HTTP_200_OK)


@api_view(['GET'])
@login_required
def read_category(request):
    categories = Category.objects.all().values('id', 'category_name')
    return Response(list(categories), status=status.HTTP_200_OK)










@api_view(['POST'])
@login_required
def create_vacancy(request):
     serializer = PostSerializer(data = request.data)
     if serializer.is_valid():
          serializer.save()
          return Response(serializer.data, status=status.HTTP_201_CREATED)
     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
@login_required
def update_vacancy(request, id):
    vac = Vacancy.objects.filter(id=id, user=request.user).first()
    if not vac:
         return Response({'error': 'Vacancy not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = PostSerializer(vac, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




@api_view(['DELETE'])
@login_required
def delete_vacancy(request, id):
    vac = Vacancy.objects.filter(id=id, user=request.user)
    if not vac:
         return Response({'error': 'Vacancy not found'}, status=status.HTTP_404_NOT_FOUND)
    vac.delete()
    return Response({'error': 'Vacancy deleted'}, status=status.HTTP_200_OK)


@api_view(['GET'])
@login_required
def read_vacancy(request):
     vac = Vacancy.objects.filter()
     title = request.query_params.get('title')
     if title:
          vac = vac.filter(title__icontains=title)
     caption = request.query_params.get('caption')
     if caption:
          vac = vac.filter(caption__icontains=caption)
     category = request.query_params.get('category')
     if category:
          vac = vac.filter(category__icontains=category)

     page_num = request.query_params.get('page', 1)
     rows = request.query_params.get('rows', 3)
     paginator = Paginator(vac, rows)
     
     serializer = PostSerializer(vac, many=True)


     page_num = request.query_params.get('page', 1)
     rows = request.query_params.get('rows', 3)
     paginator = Paginator(vac, rows)
     page = paginator.get_page(page_num)
     serializer = PostSerializer(vac, many=True)

     return Response({
        'total_vacancies': paginator.count,
        'total_pages': paginator.num_pages,
        'current_page': page_num,
        'next_page': page.next_page_number() if page.has_next() else None,
        'previous_page': page.previous_page_number() if page.has_previous() else None,
        'result': serializer.data
    })
         

         
