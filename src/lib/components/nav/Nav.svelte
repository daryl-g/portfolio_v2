<script lang="ts">
	import { page } from '$app/state';
	import { resolve } from '$app/paths';

	// Routes
	const pages = $state([
		{ label: 'Work', href: '/work' },
		{ label: 'Showcase', href: '/showcase' },
		{ label: 'Contact', href: '/contact' },
		{ label: 'Archive', href: '/archive' }
	]);

	// Check which page is active
	function isActive(href: string): boolean {
		const pathname: string = page.url.pathname;
		return pathname === href || pathname.startsWith(`${href}/`);
	}
</script>

<nav class="an-actual-map">
	<ul>
		{#each pages as item}
			<li>
				<a
					href={resolve(item.href)}
					class:active={isActive(item.href)}
					aria-current={isActive(item.href) ? 'page' : undefined}
				>
					{item.label}
				</a>
			</li>
		{/each}
	</ul>
</nav>

<style>
	/* Desktop nav */
	.an-actual-map {
		display: flex;
		flex-direction: row;
		width: 50%;
		justify-content: center;
		margin-left: auto;
		margin-right: auto;
	}

	.an-actual-map ul {
		display: flex;
		gap: 3.5rem;
		list-style: none;
	}

	.an-actual-map a {
		color: #23b8d2;
		text-decoration: none;
		font-family: 'Source Code Pro', sans-serif;
		font-size: 1.2rem;
		font-weight: 600;
		transition: color 0.3s ease;
		position: relative;
	}

	/* Nav button hovering */
	.an-actual-map a:hover {
		color: #e0af68;
	}

	/* Nav button active */
	.an-actual-map a.active {
		color: #ff4499;
	}

	/* Responsive */
	@media (max-width: 1280px) {
		.an-actual-map {
			margin-right: 0;
			justify-content: flex-end;
		}

		.an-actual-map ul {
			gap: 2.2rem;
		}
	}

	@media (max-width: 767px) {
		.an-actual-map {
			width: 100%;
			margin: 0;
			justify-content: center;
		}

		.an-actual-map ul {
			gap: 1.5rem;
		}

		.an-actual-map a {
			font-size: 1rem;
		}
	}
</style>
