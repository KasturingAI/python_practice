class RegistryMeta(type):
    _registry = {}
    def __new__(cls, name, bases, attrs):
        print(f'Invoking for {name},{bases} and {attrs}')
        new_class = super().__new__(cls,name,bases, attrs)

        if name != 'PaymentProcessor':
            cls._registry[name] = new_class
        return new_class

class PaymentProcessor(metaclass=RegistryMeta):
    def process(self): pass

class PayPal(PaymentProcessor):
    def process(self):
        print('Paypal Processor')

class Swift(PaymentProcessor):
    def process(self):
        print('Swift Payment Processor')

class Paytm(PaymentProcessor):
    def process(self):
        print('Paytm Payment Processor')

print(f'Available Payment Modes {RegistryMeta._registry.keys()}')

invoke_processor = RegistryMeta._registry['Paytm']
invoke_processor().process()