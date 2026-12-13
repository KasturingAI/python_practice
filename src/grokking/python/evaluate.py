import asyncio
async def ekyc_client():
    print('E-KYC process started for Client')
    await asyncio.sleep(10) ## Call this in the first order in gather() which takes maximum time
    return 'E-KYC process completed for Client'


async def account_onboard():
    print('Onboarding client')
    await ekyc_client()
    return 'Onboarding Completed'

async def pay_intrest():
    print('Adding Intrest to the Client account')
    await asyncio.sleep(5)
    raise ZeroDivisionError('Account Balance is Zero, so no interest is paid')

async def request_statement():
    print('Statement Request for the Client')
    await asyncio.sleep(3)
    return 'Statement Request sent successfully to client email'

async def main_agg():
    results = await asyncio.gather(
        account_onboard(),
        pay_intrest(),
        request_statement(),
        return_exceptions=True
    )
    return results

if __name__ == '__main__':
    result = asyncio.run(main_agg())
    print(result)
