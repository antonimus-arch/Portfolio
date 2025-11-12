import scrapy 

class LivroSpider(scrapy.Spider):
    name = 'livros'
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response):
        for livro in response.css('article.product_pod'):
            yield {"titulo": livro.css("h3 a::attr(title)").get(),
                "preco": livro.css(".price_color::text").get()

            }

        proxima_pagina = response.css('li.next a::attr(href)').get()
        if proxima_pagina:
            yield response.follow(proxima_pagina, self.parse)