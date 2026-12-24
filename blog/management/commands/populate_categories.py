from typing import Any

from blog.models import Category
from django.core.management.base import BaseCommand



    
class Command(BaseCommand):
    help = "This commands inserts category data "
    
    def handle(self, *args:Any, **options: Any):
        # Delete Exting data
        Category.objects.all().delete()
       
        categories= ['Sports', 'Technology', 'Art', 'Science', 'Food']
        
        for category_name in categories:    
            Category.objects.create(name= category_name)
            
        self.stdout.write(self.style.SUCCESS('Successfully Completed Inserting Data!!.'))