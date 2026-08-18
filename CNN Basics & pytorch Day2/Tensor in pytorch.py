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
print(r)