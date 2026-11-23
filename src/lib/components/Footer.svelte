<script lang="ts">
	// Take option to display social links
	let { displayLinks = true }: { displayLinks?: boolean } = $props();
	let isLinks: string = $derived(displayLinks ? 'flex' : 'none');

	// Custom component
	import Divider from './Divider.svelte';

	// Lists of links
	import links from '#lib/data/footer_socials.json';
</script>

<footer class="thingy-at-the-bottom">
	<Divider thickness={'1px'} />
	<div class="thingies-inside-thingy-at-the-bottom">
		<div class="this-is-not-a-movie-ending">
			<div class="the-actual-person-that-makes-this">
				<p>© 2026 - Daryl Dao</p>
			</div>
			<div class="just-some-extra-words">
				<p>Made with ❤️ and a lot of electronic music. Like...a lot.</p>
			</div>
		</div>
		<div class="if-someone-wants-to-i-guess" style={`display: ${isLinks}`}>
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
	</div>
</footer>

<style>
	.thingies-inside-thingy-at-the-bottom {
		margin: 2rem 0;
		display: flex;
		justify-content: space-between;
		width: 80dvw;
		margin-inline: auto;
	}

	.this-is-not-a-movie-ending p {
		font-family: 'Source Serif 4', sans-serif;
	}

	.the-actual-person-that-makes-this p {
		color: #ff4499;
		font-size: 1.2rem;
	}

	.just-some-extra-words {
		margin-top: 0.3rem;
	}

	.just-some-extra-words p {
		color: #8bbdda;
		font-size: 0.8rem;
	}

	.if-someone-wants-to-i-guess {
		display: flex;
		gap: 0.8rem;
	}

	.if-someone-wants-to-i-guess a {
		color: #23b8d2;
		font-size: 1.5rem;
	}
</style>
