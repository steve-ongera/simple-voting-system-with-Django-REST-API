from django.contrib import admin
from django import forms
from django.contrib.auth.hashers import make_password
from .models import Voter, Vote


class VoterCreationForm(forms.ModelForm):
    """Form for creating new voters in admin"""
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Password confirmation', widget=forms.PasswordInput)
    
    class Meta:
        model = Voter
        fields = ('username', 'role')

    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords don't match")
        return password2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class VoterChangeForm(forms.ModelForm):
    """Form for updating voters in admin"""
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'placeholder': 'Leave blank to keep current password'}),
        required=False,
        help_text="Leave blank to keep the current password."
    )
    
    class Meta:
        model = Voter
        fields = ('username', 'role', 'has_voted', 'password')

    def save(self, commit=True):
        user = super().save(commit=False)
        if self.cleaned_data['password']:
            user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


@admin.register(Voter)
class VoterAdmin(admin.ModelAdmin):
    """Admin interface for Voter model"""
    
    # Forms to use
    form = VoterChangeForm
    add_form = VoterCreationForm
    
    # List display
    list_display = ('username', 'role', 'has_voted', 'last_login')
    list_filter = ('role', 'has_voted', 'last_login')
    search_fields = ('username',)
    ordering = ('username',)
    
    # List per page
    list_per_page = 25
    
    # Field groupings for the detail view
    fieldsets = (
        ('User Information', {
            'fields': ('username', 'password')
        }),
        ('Role & Status', {
            'fields': ('role', 'has_voted')
        }),
        ('Login Info', {
            'fields': ('last_login',),
            'classes': ('collapse',)
        }),
    )
    
    # Fields for adding new user
    add_fieldsets = (
        ('Create New Voter', {
            'classes': ('wide',),
            'fields': ('username', 'role', 'password1', 'password2'),
        }),
    )
    
    # Read-only fields
    readonly_fields = ('last_login',)
    
    # Actions
    actions = ['mark_as_voted', 'mark_as_not_voted']
    
    def get_form(self, request, obj=None, **kwargs):
        """Use different forms for add and change"""
        if obj is None:
            kwargs['form'] = self.add_form
        else:
            kwargs['form'] = self.form
        return super().get_form(request, obj, **kwargs)
    
    def get_fieldsets(self, request, obj=None):
        """Use different fieldsets for add and change"""
        if not obj:
            return self.add_fieldsets
        return super().get_fieldsets(request, obj)
    
    def mark_as_voted(self, request, queryset):
        """Mark selected voters as having voted"""
        count = queryset.update(has_voted=True)
        self.message_user(request, f'{count} voters marked as voted.')
    mark_as_voted.short_description = "Mark selected voters as voted"
    
    def mark_as_not_voted(self, request, queryset):
        """Mark selected voters as not having voted"""
        count = queryset.update(has_voted=False)
        self.message_user(request, f'{count} voters marked as not voted.')
    mark_as_not_voted.short_description = "Mark selected voters as not voted"
    
    def get_queryset(self, request):
        """Optimize queries"""
        return super().get_queryset(request)


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    """Admin interface for Vote model"""
    
    # List display
    list_display = ('voter_username', 'candidate', 'voter_role', 'vote_id')
    list_filter = ('candidate', 'voter__role')
    search_fields = ('voter__username', 'candidate')
    ordering = ('-id',)  # Show newest votes first
    
    # List per page
    list_per_page = 25
    
    # Read-only fields (votes shouldn't be editable for integrity)
    readonly_fields = ('voter', 'candidate')
    
    # Field groupings
    fieldsets = (
        ('Vote Information', {
            'fields': ('voter', 'candidate')
        }),
    )
    
    def voter_username(self, obj):
        """Display voter's username"""
        return obj.voter.username
    voter_username.short_description = 'Voter'
    voter_username.admin_order_field = 'voter__username'
    
    def voter_role(self, obj):
        """Display voter's role"""
        return obj.voter.get_role_display()
    voter_role.short_description = 'Voter Role'
    voter_role.admin_order_field = 'voter__role'
    
    def vote_id(self, obj):
        """Display vote ID"""
        return f"Vote #{obj.id}"
    vote_id.short_description = 'Vote ID'
    vote_id.admin_order_field = 'id'
    
    def get_queryset(self, request):
        """Optimize queries by selecting related voter data"""
        queryset = super().get_queryset(request)
        return queryset.select_related('voter')
    
    def has_change_permission(self, request, obj=None):
        """Prevent editing of votes for data integrity"""
        return False
    
    def has_delete_permission(self, request, obj=None):
        """Allow deletion only for superusers"""
        return request.user.is_superuser


# Custom admin site title and header
admin.site.site_header = "Voter Management System"
admin.site.site_title = "Voter Admin"
admin.site.index_title = "Welcome to Voter Administration"


# Inline for showing votes in voter admin (optional)
class VoteInline(admin.StackedInline):
    """Inline for showing vote in voter detail"""
    model = Vote
    extra = 0
    readonly_fields = ('candidate',)
    can_delete = False
    
    def has_add_permission(self, request, obj=None):
        """Prevent adding votes through inline"""
        return False

# To use the inline, uncomment the next line:
# VoterAdmin.inlines = [VoteInline]