<script lang="ts">
	import { resolve } from '$app/paths';

	// Custom components
	import Nav from '#lib/components/nav/Nav.svelte';

	// Lists of social links
	import links from '#lib/data/footer_socials.json';
</script>

<header class="thingy-at-the-top">
	<a href={resolve('/', {})} class="take-me-home-country-roads">
		<div class="fancy-way-to-say-who-i-am">
			<p>Daryl Dao</p>
		</div>
	</a>
	<Nav />
	<div class="for-someone-out-there-i-guess">
		{#each links as link}
			<a
				href={link.link}
				aria-label={link.label}
				target="_blank"
				rel="noopener"
				referrerpolicy="no-referrer-when-downgrade"
			>
				<i class="fa-{link.pack} fa-{link.icon}"></i>
			</a>
		{/each}
	</div>
</header>

<style>
	.thingy-at-the-top {
		display: flex;
		position: relative;
		top: 1.5rem;
		margin-inline: auto;
		margin-bottom: 1rem;
		z-index: 1;
	}

	.fancy-way-to-say-who-i-am {
		text-decoration: none;
		font-family: 'Roboto Slab', sans-serif;
		font-weight: 500;
		font-size: 1.5rem;
		color: #e0af68;
	}

	/* Social links styling */
	.for-someone-out-there-i-guess {
		display: flex;
		gap: 0;
		padding: 0.5rem 0.8rem;
		background-color: #0e1015;
		border-radius: 20px;
	}

	.for-someone-out-there-i-guess a {
		color: #23b8d2;
		font-size: 1.1rem;
	}

	.for-someone-out-there-i-guess a:hover {
		color: #ff4499;
	}

	/* Shows all links only when hovers or focus */
	.for-someone-out-there-i-guess a:not(:first-child) {
		display: block;
		min-width: 0;
		max-width: 0;
		margin-left: 0;
		overflow: hidden;
		white-space: nowrap;
		opacity: 0;
		transform: translateX(5px);
		visibility: hidden;
		pointer-events: none;
		transition:
			max-width 300ms ease,
			margin-left 300ms ease,
			opacity 200ms ease,
			transform 300ms ease,
			visibility 0s linear 300ms;
	}

	.for-someone-out-there-i-guess:hover a:not(:first-child),
	.for-someone-out-there-i-guess:focus-within a:not(:first-child) {
		max-width: 1.5rem;
		margin-left: 0.5rem;
		opacity: 1;
		transform: translateX(0);
		visibility: visible;
		pointer-events: auto;
		transition:
			max-width 300ms ease,
			margin-left 300ms ease,
			opacity 200ms ease,
			transform 300ms ease,
			visibility 0s;
	}

	/* Responsive layout */
	@media screen and (min-width: 1280px) {
		.thingy-at-the-top {
			width: 60dvw;
		}
	}

	@media screen and (max-width: 1279px) {
		.thingy-at-the-top {
			width: 90dvw;
		}

		.for-someone-out-there-i-guess {
			display: none;
			visibility: hidden;
		}
	}

	@media screen and (max-width: 767px) {
		.thingy-at-the-top {
			flex-direction: column;
			gap: 0.7rem;
			justify-content: center;
			text-align: center;
		}
	}
</style>
