from sklearn.linear_model import Perceptron
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split

x,y  = make_classification(n_samples=1000, n_features=10, n_classes=2, random_state=42)

# x-> input of 1000 rows, 10 columns
# y-> output of two classes (0,1)
x_train, x_test, y_train, y_test = train_test_split(x,y,random_state=42)

clf = Perceptron(
    max_iter=1000, #1000 epoch
    eta0=0.1,      #learning rate
    random_state=42,
    tol=1e-3,      #stop if improvement is smaller than this
    shuffle=True
)
# training input and output
clf.fit(x_train,y_train)

# testing input and output
accuracy = clf.score(x_test,y_test)
print(f"The accuracy is {accuracy}")