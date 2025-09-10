from selene import browser, be, have


def test_success_login_wiki():

    browser.open('https://auth.wikimedia.org/ruwiki/wiki/%D0%A1%D0%BB%D1%83%D0%B6%D0%B5%D0%B1%D0%BD%D0%B0%D1%8F:%D0%92%D1%85%D0%BE%D0%B4?useformat=desktop&usesul3=1&returnto=%D0%A1%D0%BB%D1%83%D0%B6%D0%B5%D0%B1%D0%BD%D0%B0%D1%8F%3A%D0%9F%D0%BE%D0%B8%D1%81%D0%BA&returntoquery=go%3D%25D0%259F%25D0%25B5%25D1%2580%25D0%25B5%25D0%25B9%25D1%2582%25D0%25B8%26search%3D&centralauthLoginToken=2dfcc5dde97366ce882b1cda4ef01057')

    browser.element('input[name=wpName]').type('Egorrka13')
    browser.element('input[name=wpPassword]').type('3T+-fAD%Ur5%.Fu')

    browser.element('.mw-htmlform-submit').click() #логин
    
    