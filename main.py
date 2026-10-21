from controllers.cart_controller import CartController
from views.view import View

def main():
    controller = CartController()

    app_view = View(controller=controller)
    app_view.run()

if __name__ == "__main__":
    main()