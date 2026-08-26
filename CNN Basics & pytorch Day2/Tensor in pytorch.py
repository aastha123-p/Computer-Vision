import torch 
#using empty tensor to create a tensor of size 2x3
x = torch.empty(2, 3)
print(x)
y = torch.zeros(2, 3) #using zeros to create a tensor of size 2x3
print(y)
z= torch.randn(2, 3) #using randn to create a tensor of size 2x3
print(z)
torch.manual_seed(42) #setting the seed for reproducibility
r = torch.rand(2, 3) #using rand to create a tensor of size 2x3
<<<<<<< HEAD
print(r)

e = torch.tensor([[-1, -2, -3,-4, -5, -6]]) 
abs_e = torch.abs(e) #using abs to get the absolute value of the tensor
print(abs_e)

# numpy and pytorch interconversion
import numpy as np
a = torch.tensor([[1, 2], [3, 4]])
b = a.numpy() #converting pytorch tensor to numpy array
print(b)
print(type(b)) #checking the type of the numpy array
=======
print(r)
>>>>>>> ca8258f494bdfcfe497b77f0c7965897238b8f17
