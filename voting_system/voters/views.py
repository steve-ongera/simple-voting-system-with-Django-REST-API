from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth import authenticate
from .models import Voter, Vote

# LOGIN
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)
    if user is not None:
        return Response({
            "message": "Login successful",
            "role": user.role,
            "has_voted": user.has_voted
        })
    return Response({"error": "Invalid credentials"}, status=400)


# VOTING
@api_view(['POST'])
def cast_vote(request):
    username = request.data.get('username')
    candidate = request.data.get('candidate')

    try:
        voter = Voter.objects.get(username=username)
    except Voter.DoesNotExist:
        return Response({"error": "Voter not found"}, status=404)

    if voter.has_voted:
        return Response({"error": "You have already voted"}, status=400)

    Vote.objects.create(voter=voter, candidate=candidate)
    voter.has_voted = True
    voter.save()

    return Response({"message": f"{username} voted for {candidate}"})
