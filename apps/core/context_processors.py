NAV_GROUPS = {
	'home': 'home',
	'about': 'company',
	'team': 'company',
	'faq': 'company',
	'privacy-policy': 'company',
	'terms-and-conditions': 'company',
	'services': 'services',
	'web-development': 'services',
	'seo': 'services',
	'mobile-app-development': 'services',
	'ecommerce-development': 'services',
	'ui-ux-design': 'services',
	'portfolio-list': 'portfolio',
	'portfolio-detail': 'portfolio',
	'case-study': 'portfolio',
	'blog-list': 'blog',
	'blog-detail': 'blog',
	'contact': 'contact',
	'thank-you': 'contact',
}


def navigation(request):
	resolver_match = getattr(request, 'resolver_match', None)
	active_nav_page = getattr(resolver_match, 'url_name', '') or ''

	return {
		'active_nav_page': active_nav_page,
		'active_nav_group': NAV_GROUPS.get(active_nav_page, ''),
	}
