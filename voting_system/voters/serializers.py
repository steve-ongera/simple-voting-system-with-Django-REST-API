from rest_framework import serializers
from .models import Voter, Vote

class VoterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Voter
        fields = ['id', 'username', 'role', 'has_voted']


class VoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vote
        fields = ['voter', 'candidate']
