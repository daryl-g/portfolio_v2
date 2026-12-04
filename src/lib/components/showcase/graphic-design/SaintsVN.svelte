<script lang="ts">
	// Post contents
	type PostImage = { src: string; alt: string };
	type SocialPost = { title: string; images: PostImage[] };

	const posts: SocialPost[] = [
		{
			title: 'Post-match graphics →',
			images: [
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/m-5-saints-vs-chelsea-ft-479535341-e1734999826386.png',
					alt: 'Post-match graphic for the match between Southampton and Chelsea during matchday 5 of the 2022/23 Premier League season'
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/mb-13-saints-b-vs-middlesbrough.png',
					alt: 'Post-match graphic for the match between Southampton U23 and Middlesbrough U23 during the 2022/23 Premier League B season'
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/m-fa-crystal-palace-vs-saints.png',
					alt: 'Post-match graphic for the match between Crystal Palace and Southampton during the 2022/23 FA Cup season'
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/w-3-crystal-palace-vs-saints.png',
					alt: "Post-match graphic for the match between Crystal Palace Womens and Southampton Womens during matchday 3 of the 2022/23 FA Women's Championship season"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/m-18-fulham-vs-saints-ft.png',
					alt: 'Post-match graphic for the match between Fulham and Southampton during matchday 18 of the 2022/23 Premier League season'
				}
			]
		},
		{
			title: 'Pre-match graphics →',
			images: [
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/pl-27-man-utd-vs-southampton-3745538974-e1734999488681.png',
					alt: 'Pre-match graphic for the match between Manchester United and Southampton during matchday 27 of the 2022/23 Premier League season'
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/fa-crystal-palace-vs-southampton-3792229183-e1734999528991.png',
					alt: 'Pre-match graphic for the match between Crystal Palace and Southampton during the 2022/23 FA Cup season'
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/cc-southampton-vs-newcastle-united-2264209913-e1734999440985.png',
					alt: 'Pre-match graphic for the match between Southampton and Newcastle United during the 2022/23 Carabao Cup season'
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/w-4-bristol-city-vs-saints-3582257775-e1734999572818.png',
					alt: "Pre-match graphic for the match between Bristol City Womens and Southampton Womens during matchday 4 of the 2022/23 FA Women's Championship season"
				}
			]
		},
		{
			title: 'Loan watch & International recaps →',
			images: [
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/w10-nathan-tella.png',
					alt: "A Loan Watch graphic for tracking progress of loaned out players, for Week 10 of the 2022/23 season with Burnley's Nathan Tella in the spotlight"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/w12-will-smallbone.png',
					alt: "A Loan Watch graphic for tracking progress of loaned out players, for Week 12 of the 2022/23 season with Stoke City's Will Smallbone in the spotlight"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/w16-mateusz-lis.png',
					alt: "A Loan Watch graphic for tracking progress of loaned out players, for Week 16 of the 2022/23 season with ESTAC Troyes's Mateusz Lis in the spotlight"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/int-w8-armel-bella-kotchap.png',
					alt: "An International Recap graphic for tracking progress of players called up for international duty, for Week 8 of the 2022/23 season with Germany's Armel Bella-Kotchap in the spotlight"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/int-w30-romeo-lavia.png',
					alt: "An International Recap graphic for tracking progress of players called up for international duty, for Week 30 of the 2022/23 season with Belgium's Romeo Lavia in the spotlight"
				}
			]
		},
		{
			title: 'Starting lineups →',
			images: [
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/pl-13-arsenal.png',
					alt: "Southampton's starting lineup and substitutes against Arsenal for their match during matchday 13 of the 2022/23 Premier League season"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/fa-crystal-palace.png',
					alt: "Southampton's starting lineup and substitutes against Crystal Palace for their match during the 2022/23 FA Cup"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/cc-newcastle-2nd.png',
					alt: "Southampton's starting lineup and substitutes against Newcastle United for their second match during the 2022/23 Carabao Cup"
				}
			]
		},
		{
			title: 'Transfer round-ups →',
			images: [
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/rumour-james-ward-prowse.png',
					alt: "A Transfer Round-up graphic highlighting the rumour that Southampton's James Ward-Prowse was being targeted by Tottenham Hotspur"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/confirmed-carlos-alcaraz.png',
					alt: "A Transfer Round-up graphic highlighting Southampton's confirmed signing of Carlos Alcaraz from Racing Club"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/confirmed-kamaldeen-sulemana.png',
					alt: "A Transfer Round-up graphic highlighting Southampton's confirmed signing of Kamaldeen Sulemana from Stade Rennais"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/confirmed-duje-caleta-car.png',
					alt: "A Transfer Round-up graphic highlighting Southampton's confirmed signing of Duje Caleta-Car from Olympique de Marseille"
				}
			]
		},
		{
			title: 'Specials/One-offs →',
			images: [
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/september-22.png',
					alt: 'A list of Southampton players who got called up for international duty during the September 2022 international window'
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/kwp_jwp.png',
					alt: "A graphic highlighting Southampton's Kyle Walker-Peters and James Ward-Prowse in England national team's colours"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/post-saints-vs-chelsea.png',
					alt: "A Post-match Analysis graphic for Southampton's 2-1 win over Chelsea during the 2022/23 Premier League season"
				},
				{
					src: 'https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/pl-5-armel-bella-kotchap-vs-chelsea.png',
					alt: "A stats graphic highlighting Armel Bella-Kotchap's statistics against Chelsea during the 2022/23 Premier League season"
				}
			]
		}
	];

	// Custom component
	import Expander from '#lib/components/Expander.svelte';
</script>

<Expander
	header={'Southampton FC Vietnam'}
	subheader={'2014-2023'}
	bgColour={'#b81a28'}
	headerColour={'#fff'}
	subheaderColour={'#c0c0c0'}
	nativeScroll={true}
>
	<div class="very-toxic-social-media">
		<a
			class="facebook-header"
			href="https://www.facebook.com/SaintsVN"
			target="_blank"
			rel="noopener"
			referrerpolicy="no-referrer-when-downgrade"
		>
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261130_132721-region.png"
				alt="Facebook page header of Southampton FC Vietnam page"
			/>
		</a>
		<div class="doomposting">
			{#each posts as post}
				<section class="social-media-post">
					<div class="post-header">
						<img
							src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-24_101026930.png"
							alt="Southampton FC Vietnam logo"
						/>
						<div class="post-info">
							<h2>Southampton FC Vietnam</h2>
							<p>2022-2023</p>
						</div>
					</div>
					<h3 class="post-title">{post.title}</h3>
					<div class="a-ton-of-images">
						{#each post.images as image}
							<img src={image.src} alt={image.alt} />
						{/each}
					</div>
				</section>
			{/each}
			<section class="social-media-post" style="margin-bottom: 1rem;">
				<div class="post-header">
					<img
						src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-24_101026930.png"
						alt="Southampton FC Vietnam logo"
					/>
					<div class="post-info">
						<h2>Southampton FC Vietnam</h2>
						<p>2022-2023</p>
					</div>
				</div>
				<h3 class="post-title">
					Special shoutout to my friend, Nhan Nguyen, for creating the page's logo and running the
					page with me since 2014!
				</h3>
			</section>
		</div>
	</div>
</Expander>

<style>
	.very-toxic-social-media {
		display: flex;
		flex-direction: column;
		justify-content: center;
		align-items: center;
		background-color: #e9ebed;
	}

	.facebook-header {
		width: 60%;
	}

	.facebook-header img {
		border-bottom-left-radius: 20px;
		border-bottom-right-radius: 20px;
	}

	.doomposting {
		width: 60%;
		display: flex;
		flex-direction: column;
		gap: 1rem;
		justify-content: center;
		align-items: center;
		margin-top: 0.5rem;
	}

	.social-media-post {
		display: flex;
		flex-direction: column;
		background-color: #f3f5f5;
		border-radius: 20px;
	}

	.post-header {
		width: 100%;
		height: 60px;
		display: flex;
		flex-direction: row;
		gap: 0.6rem;
		padding: 0.6rem 0.7rem 0.1rem;
	}

	.post-header img {
		aspect-ratio: 1 / 1;
		border-radius: 50%;
	}

	.post-info h2 {
		font-weight: 600;
		font-size: clamp(0.9rem, 1dvw, 1.1rem);
	}

	.post-info p {
		font-weight: 400;
		font-size: 0.8rem;
	}

	.post-title {
		margin: 0.2rem 0 0.5rem 0.7rem;
		font-weight: 500;
		font-size: clamp(0.9rem, 1dvw, 1.1rem);
	}

	.a-ton-of-images {
		max-width: 100%;
		display: flex;
		flex-direction: row;
		gap: 0.2rem;
		margin-bottom: clamp(1rem, 1dvh, 1.5rem);
		overflow-x: auto;
	}

	.a-ton-of-images img {
		flex: 0 0 auto;
		width: auto;
		height: auto;
		object-fit: contain;
	}

	@media (max-width: 480px) {
		.facebook-header {
			width: 100%;
		}

		.doomposting {
			width: 100%;
		}
	}
</style>
