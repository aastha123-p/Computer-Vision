import torch
# requires_grad=True to track the gradients
#torch.tensor(value, requires_grad=True) is used to create a tensor

'''w = torch.tensor([[1., 2.], [3., 4.]], requires_grad=True)
x = torch.tensor([[5., 6.], [7., 8.]])
y = w*x
print(y)

print(w)'''

'''x = torch.tensor(2.0)
w = torch.tensor(3.0, requires_grad=True)
y_pred = w * x
print(y_pred)
y_true = torch.tensor(12.0)
loss = (y_pred - y_true)**2
print(loss)
loss.backward() #computes the gradient of the loss with respect to w
print(w.grad) #prints the gradient of the loss with respect to w'''
w = torch.tensor(3.0, requires_grad=True)

lr = 0.01 #learning rate
x = torch.tensor(2.0)
y_true = torch.tensor(12.0)
y_pred = w * x

loss = (y_pred - y_true)**2
loss.backward() #computes the gradient of the loss with respect to w
print("before update")
print("w:", w)
print("loss",loss.item())
print("gradient:", w.grad.item())

with torch.no_grad(): #to update the weights without tracking the gradients
    w -= lr * w.grad
    w.grad.zero_() #to reset the gradients to zero
    print("after update")
    print("w:", w.item()) 
