from django.db import models

class ProjectModel(models.Model):
    status=[
        ('pending','pending'),
        ('ongoing','ongoing'),
        ('completed','completed'),

    ]
    projectName=models.CharField(max_length=200,null=True)
    description=models.TextField(max_length=200,null=True)
    status=models.CharField(max_length=200,null=True,choices=status)
    Deadline=models.DateField(null=True)

    def __str__(self):
        return self.projectName
    

    

